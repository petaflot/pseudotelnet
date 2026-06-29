#!/usr/bin/env python
# vim: noet ts=4 number nowrap

import json
from dataclasses import dataclass, asdict
from datetime import datetime
from typing import List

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
		self.selected = 0
		self.search_filter = None

	def add(self, direction: Direction, text: str, raw: str):
		self.entries.append(
			HistoryEntry(
				ts=datetime.now().timestamp(),
				direction=direction.value,
				text=text,
				raw=raw,
			)
		)

		if len(self.entries) > self.limit:
			self.entries.pop(0)

		self.selected = len(self.entries) - 1

	def clear(self):
		self.entries.clear()
		self.selected = 0

	def move(self, delta: int):
		if not self.entries:
			return
		self.selected = max(0, min(len(self.entries) - 1, self.selected + delta))

	def current(self):
		if not self.entries:
			return None
		return self.entries[self.selected]

	def to_json(self) -> str:
		return json.dumps([asdict(e) for e in self.entries], indent=2)

	def save(self, path: str):
		with open(path, "w", encoding="utf-8") as f:
			f.write(self.to_json())

	def load(self, path: str):
		with open(path, "r", encoding="utf-8") as f:
			data = json.load(f)

		self.entries = [HistoryEntry(**e) for e in data]
		self.selected = len(self.entries) - 1 if self.entries else 0
