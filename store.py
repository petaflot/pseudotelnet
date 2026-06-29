#!/usr/bin/env python
# vim: noet ts=4 number nowrap

from state import AppState
from reducer import reduce


class Store:
	def __init__(self):
		self.state = AppState()
		self.subscribers = []

	def subscribe(self, fn):
		self.subscribers.append(fn)

	async def dispatch(self, event):
		self.state = reduce(self.state, event)
		for s in self.subscribers:
			s(self.state)
