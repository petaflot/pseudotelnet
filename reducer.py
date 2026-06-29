#!/usr/bin/env python
# vim: noet ts=4 number nowrap

from state import AppState
from events import Event, EventType


def reduce(state: AppState, event: Event) -> AppState:
	if event.type == EventType.CONNECT:
		state.status = "connected"

	elif event.type == EventType.DISCONNECT:
		state.status = "disconnected"

	elif event.type == EventType.INFO:
		state.status = event.text

	elif event.type in (EventType.TX, EventType.RX, EventType.DEBUG, EventType.WARN, EventType.ERROR, EventType.FATAL):
		state.history.append(event)
		state.selected_index = len(state.history) - 1

	return state
