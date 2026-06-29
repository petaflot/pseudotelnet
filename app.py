#!/usr/bin/env python
# vim: noet ts=4 number nowrap

import asyncio

from textual.app import App, ComposeResult
from textual.containers import Container
from textual.widgets import Input, Static

from config import Config, Direction
from history import History
from widgets import HistoryPanel
from protocol import TerminatedProtocol
from transport import TCPTransport


class TCPClientApp(App):
	CSS = """
	#root {
		layout: grid;
		grid-size: 1 3;
		grid-rows: 1fr auto auto;
		height: 100%;
	}

	#history {
		border: round $surface;
	}

	#status {
		height: 1;
		background: $boost;
	}

	#input {
		height: 3;
		border: round $accent;
	}
	"""

	BINDINGS = [
		("ctrl+c", "quit", "Quit"),
	]

	def __init__(self, config: Config):
		super().__init__()
		self.config = config

		self.history = History(config.history_limit)
		self.transport = TCPTransport(config.host, config.port)
		self.protocol = TerminatedProtocol()

	def compose(self) -> ComposeResult:
		with Container(id="root"):
			yield HistoryPanel(id="history")
			yield Static("disconnected", id="status")
			yield Input(placeholder="type...", id="input")

	async def on_mount(self):
		# register event callback (NO polling)
		self.history.set_on_add(self._on_history_add)

		asyncio.create_task(self.connection_loop())

	def _on_history_add(self, entry):
		# safe cross-thread UI update
		self.call_later(self._push_history, entry)

	def _push_history(self, entry):
		panel = self.query_one("#history", HistoryPanel)
		panel.add_entry(entry)

	async def connection_loop(self):
		while True:
			try:
				await self.transport.connect()
				self.history.add(Direction.INFO, "connected", "")

				await self.receiver_loop()

			except Exception as e:
				self.history.add(Direction.ERROR, str(e), "")

				if not self.config.reconnect:
					return

				await asyncio.sleep(self.config.reconnect_delay)

	async def receiver_loop(self):
		while True:
			data = await self.transport.read()
			msg = self.protocol.feed(data)

			for m in msg:
				self.history.add(Direction.RX, m, m)

	async def on_input_submitted(self, event: Input.Submitted):
		text = event.value

		await self.transport.send(self.protocol.encode(text))
		self.history.add(Direction.TX, text, text)

		event.input.value = ""
