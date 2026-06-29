#!/usr/bin/env python
# vim: noet ts=4 number nowrap

from dataclasses import dataclass
from datetime import datetime
from typing import List, Callable, Optional
from config import Direction


@dataclass
class HistoryEntry:
	ts: float
	direction: str
	text: str
	raw: str


class History:
	def __init__(self, limit: int = 10_000):
		self.limit = limit
		self.entries: List[HistoryEntry] = []
		self._on_add: Optional[Callable[[HistoryEntry], None]] = None

	def set_on_add(self, cb):
		self._on_add = cb

	def add(self, direction: Direction, text: str, raw: str):
		entry = HistoryEntry(
			ts=datetime.now().timestamp(),
			direction=direction.value,
			text=text,
			raw=raw,
		)

		self.entries.append(entry)

		if len(self.entries) > self.limit:
			self.entries.pop(0)

		if self._on_add:
			self._on_add(entry)
