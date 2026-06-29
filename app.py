#!/usr/bin/env python
# vim: noet ts=4 number nowrap

import asyncio

from textual.app import App, ComposeResult
from textual.containers import Container
from textual.widgets import Input, Static

from ui.history import HistoryPanel


class TCPApp(App):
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

	def __init__(self, session, queue):
		super().__init__()
		self.session = session
		self.queue = queue
		self.status = "disconnected"

	def compose(self) -> ComposeResult:
		with Container(id="root"):
			yield HistoryPanel(id="history")
			yield Static("disconnected", id="status")
			yield Input(placeholder="type...", id="input")

	async def on_mount(self):
		self.history = self.query_one("#history", HistoryPanel)
		asyncio.create_task(self.event_loop())
		await self.session.start()

	async def event_loop(self):
		history = self.query_one("#history", HistoryPanel)
		status = self.query_one("#status", Static)

		while True:
			event = await self.queue.get()

			# always update history
			history.add_event(event)

			# ALSO update status if relevant
			if event.type.value == "INFO" and event.text in {"connected", "disconnected"}:
				self.status = event.text
				status.update(self.status)

	async def on_input_submitted(self, event: Input.Submitted):
		await self.session.send(event.value)
		event.input.value = ""
