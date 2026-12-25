#!/usr/bin/env python
# vim: noet ts=4 number nowrap

from rich.text import Text
from textual.widgets import ListView, ListItem, Static


class HistoryPanel(ListView):
	def add_event(self, event):
		#self.append(ListItem(Static(f"{event.type.name}: {event.text}")))
		# ANSI colors, but no textual markup: square brackets are only text (some servers still escape them)
		self.append(ListItem(Static(Text.from_ansi(event.text.replace(r'\[', '[')))))
		self.index = len(self.children) - 1
		self.scroll_end(animate=False)
