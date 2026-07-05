#!/usr/bin/env python
# vim: noet ts=4 number nowrap

from pseudotelnet.state import AppState
from pseudotelnet.events import Event, EventType


class Store:
	def __init__(self):
		self.state = AppState()
		self.subscribers = []

	def subscribe(self, fn):
		self.subscribers.append(fn)

	async def dispatch(self, event):
		if event.type == EventType.CONNECT:
			self.state.status = "connected"

		elif event.type == EventType.DISCONNECT:
			self.state.status = "disconnected"

		elif event.type == EventType.INFO:
			self.state.status = event.text

		elif event.type in (EventType.TX, EventType.RX, EventType.DEBUG, EventType.WARN, EventType.ERROR, EventType.FATAL):
			self.state.history.append(event)
			self.state.selected_index = len(self.state.history) - 1

		for s in self.subscribers:
			s(self.state)
