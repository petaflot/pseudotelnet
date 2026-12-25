#!/usr/bin/env python
# vim: noet ts=4 number nowrap

from rich.text import Text
from textual.widgets import ListView, ListItem, Static

from pseudotelnet.events import EventType


class HistoryItem(ListItem):
	"""Tells the history panel when it was laid out for the first time: only then is its position known."""
	def __init__(self, *children, sent=False):
		super().__init__(*children)
		self.sent = sent	# True for our own messages
		self.laid_out = False

	def on_resize(self):
		if not self.laid_out:
			self.laid_out = True
			self.parent.item_laid_out(self)


class HistoryPanel(ListView):
	MAX_ITEMS = 20

	following = True	# False once the user scrolled up, until they are back at the very bottom
	_auto_scrolling = False	# True while the panel (ie. not the user) is scrolling

	def watch_scroll_y(self, old, new):
		super().watch_scroll_y(old, new)
		if new >= self.max_scroll_y:
			self.following = True
		elif new < old and not self._auto_scrolling:
			self.following = False

	def scroll_to_widget(self, *args, **kwargs):
		# changing the index makes ListView scroll: not wanted when we do it ourselves
		if self._auto_scrolling:
			return False
		return super().scroll_to_widget(*args, **kwargs)

	def follow(self):
		"""Go to the very bottom and resume autoscrolling"""
		self.following = True
		self.scroll_end(animate=False, immediate=True)

	def action_scroll_end(self):
		# [end] key: no animation, a message received meanwhile would move the bottom out of reach
		self.follow()

	def add_events(self, events):
		# mounting and removing are asynchronous: queue the work so that batches are handled in order
		self.call_next(self._add_events, events[-self.MAX_ITEMS:])

	async def _add_events(self, events):
		# make room first, so that nothing moves anymore once the new items are laid out
		# (but not while the user is reading older messages: the text would move under their eyes)
		excess = len(self.children) + len(events) - self.MAX_ITEMS
		if excess > 0 and self.following:
			await self.remove_children(self.children[:excess])
		await self.extend([self._make_item(e) for e in events])

	def _make_item(self, event):
		# ANSI colors, but no textual markup: square brackets are only text (some servers still escape them)
		return HistoryItem(Static(Text.from_ansi(event.text.replace(r'\[', '['))), sent=event.type is EventType.TX)

	def item_laid_out(self, item):
		if not self.children or item is not self.children[-1]:
			return	# a newer message follows, it will do the scrolling

		if not self.following:
			return

		self._auto_scrolling = True
		try:
			self.index = None	# once the list is full the last index never changes: force the highlight to update
			self.index = len(self.children) - 1
			# scroll_to() clamps to the end of the history, so a message that fits in the window is always
			# shown at the bottom. A taller one is shown from its first line, or up to its last line if we sent it.
			region = item.virtual_region
			self.scroll_to(y=region.bottom if item.sent else region.y, animate=False, immediate=True)
		finally:
			self._auto_scrolling = False
