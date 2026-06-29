#!/usr/bin/env python
# vim: noet ts=4 number nowrap

from dataclasses import dataclass
from typing import List

from events import Event


@dataclass(slots=True)
class HistoryEntry:
	event: Event
	ts: float


class History:
	def __init__(self, limit: int = 10_000):
		self.limit = limit
		self.items: List[HistoryEntry] = []

	def add(self, entry: HistoryEntry):
		self.items.append(entry)

		if len(self.items) > self.limit:
			self.items.pop(0)