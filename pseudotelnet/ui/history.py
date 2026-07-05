#!/usr/bin/env python
# vim: noet ts=4 number nowrap

from textual.widgets import ListView, ListItem, Static


class HistoryPanel(ListView):
	def add_event(self, event):
		#if event.type == EventType.RX:
		self.append(ListItem(Static(f"{event.type.name}: {event.text}")))
		self.index = len(self.children) - 1
		self.scroll_end(animate=False)
