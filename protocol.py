#!/usr/bin/env python
# vim: noet ts=4 number nowrap

from abc import ABC, abstractmethod
from config import TERMINATOR


class Protocol(ABC):
	@abstractmethod
	def encode(self, text: str) -> bytes:
		pass

	@abstractmethod
	def feed(self, data: bytes) -> list[str]:
		pass


class TerminatedProtocol(Protocol):
	def __init__(self, terminator: bytes = TERMINATOR):
		self.terminator = terminator
		self.buffer = b""

	def encode(self, text: str) -> bytes:
		return text.encode("utf-8") + self.terminator

	def feed(self, data: bytes) -> list[str]:
		self.buffer += data
		msgs = []

		while self.terminator in self.buffer:
			line, self.buffer = self.buffer.split(self.terminator, 1)
			msgs.append(line.decode("utf-8", errors="replace"))

		return msgs


class RawProtocol(Protocol):
	def encode(self, text: str) -> bytes:
		return text.encode("utf-8")

	def feed(self, data: bytes) -> list[str]:
		return [data.decode("utf-8", errors="replace")]
