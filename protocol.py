#!/usr/bin/env python
# vim: noet ts=4 number nowrap


class Protocol:
	def encode(self, text: str) -> bytes:
		return text.encode() + b"\r\n"

	def decode(self, data: bytes) -> str:
		return data.decode(errors="replace")
