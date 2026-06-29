#!/usr/bin/env python
# vim: noet ts=4 number nowrap

from abc import ABC, abstractmethod


class Protocol(ABC):
	@abstractmethod
	def encode(self, text: str) -> bytes:
		pass

	@abstractmethod
	def decode(self, data: bytes) -> str:
		pass


class CRLFProtocol(Protocol):
	def encode(self, text: str) -> bytes:
		return text.encode("utf-8") + b"\r\n"

	def decode(self, data: bytes) -> str:
		return data.decode("utf-8", errors="replace")