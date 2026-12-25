#!/usr/bin/env python
# vim: noet ts=4 number nowrap

import asyncio
from textual.app import App
from textual.containers import Container
from textual.widgets import Input, Static

from pseudotelnet.ui.history import HistoryPanel

#from q import q

class FDXApp(App):
	CSS = """
	#root {
		layout: grid;
		grid-size: 1 3;
		grid-rows: 1fr auto auto;
		height: 100%;
	}
	"""

	def __init__(self, session):
		super().__init__()
		self.session = session
		self.n_shown = 0	# how many events of state.history were passed to the history panel

	def compose(self):
		with Container(id="root"):
			yield HistoryPanel(id="history")
			yield Static("disconnected", id="status")
			yield Input(id="input")

	async def on_mount(self):
		self.history = self.query_one("#history", HistoryPanel)
		self.status = self.query_one("#status", Static)
		self.input = self.query_one("#input", Input)

		self.session.store.subscribe(self.on_state)

		await self.session.start()

		self.set_focus(self.input)

	def on_state(self, state):
		self.status.update(state.status)
		# only pass on what is new: a status change alone must not touch the history (nor scroll it)
		new = state.history[self.n_shown:]
		if new:
			self.n_shown = len(state.history)
			self.history.add_events(new)

	async def on_input_submitted(self, event: Input.Submitted):
		if not event.value.strip():	# nothing to send: go back to the end of the history instead
			event.input.value = ""
			self.history.follow()
			return

		# TODO send context!
		#q("on_input_submitted()", (event.value,))
		await self.session.send(('context', event.value,))
		event.input.value = ""
