#!/usr/bin/env python
# vim: noet ts=4 number nowrap

import asyncio
import time

from textual.app import App, ComposeResult
from textual.widgets import Input, Static
from textual.containers import Vertical, Horizontal
from textual.reactive import reactive

from config import Config, Direction, InputMode
from history import History
from protocol import TerminatedProtocol, RawProtocol
from transport import TCPTransport


class HistoryView(Static):
	pass


class StatusBar(Static):
	pass


class TCPClientApp(App):
	BINDINGS = [
		("ctrl+h", "focus_history", "History"),
		("ctrl+i", "focus_input", "Input"),
		("ctrl+a", "toggle_select", "Select"),
		("ctrl+c", "quit", "Quit"),
		("ctrl+l", "clear_history", "Clear"),
		("ctrl+s", "save_history", "Save"),
		("up", "history_up", "Up"),
		("down", "history_down", "Down"),
	]

	auto_scroll = reactive(True)

	def __init__(self, config: Config):
		super().__init__()
		self.config = config
		self.history = History(config.history_limit)
		self.transport = TCPTransport(config.host, config.port)

		self.protocol = (
			TerminatedProtocol()
			if config.protocol == "terminated"
			else RawProtocol()
		)

		self._running = True

	def compose(self) -> ComposeResult:
		yield Vertical(
			HistoryView(id="history"),
			StatusBar(id="status"),
			Input(placeholder="Type message...", id="input"),
		)

	async def on_mount(self):
		self.set_interval(0.1, self.refresh_view)
		asyncio.create_task(self.connection_loop())

	def refresh_view(self):
		h = self.query_one("#history", HistoryView)
		s = self.query_one("#status", StatusBar)

		lines = []
		for e in self.history.entries[-200:]:
			ts = time.strftime("%H:%M:%S", time.localtime(e.ts)) if self.config.timestamps else ""
			lines.append(f"{ts} {e.direction}: {e.text}")

		h.update("\n".join(lines))

		s.update(
			f"{self.config.host}:{self.config.port} | "
			f"{'AUTO' if self.auto_scroll else 'LOCK'} | "
			f"{self.config.protocol}"
		)

	async def connection_loop(self):
		while self._running:
			try:
				await self.transport.connect()
				self.history.add(Direction.INFO, "connected", "")
				await self.receiver_loop()

			except Exception as e:
				self.history.add(Direction.ERROR, str(e), "")
				if not self.config.reconnect:
					return
				await asyncio.sleep(self.config.reconnect_delay)

	def action_focus_history(self):
		self.query_one("#history").focus()

	def action_focus_input(self):
		self.query_one("#input").focus()

	def action_toggle_select(self):
		self.auto_scroll = not self.auto_scroll

	def action_history_up(self):
		self.history.move(-1)

	def action_history_down(self):
		self.history.move(1)

	def action_clear_history(self):
		self.history.clear()

	def action_save_history(self):
		self.history.save(self.config.history_file)

	async def on_input_submitted(self, event: Input.Submitted):
		text = event.value
		await self.send(text)
		event.input.value = ""

	async def send(self, text: str):
		data = self.protocol.encode(text)
		await self.transport.send(data)
		self.history.add(Direction.TX, text, text)

	async def receiver_loop(self):
		while True:
			data = await self.transport.read()
			if not data:
				break

			msgs = self.protocol.feed(data)
			for m in msgs:
				self.history.add(Direction.RX, m, m)
