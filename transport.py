#!/usr/bin/env python
# vim: noet ts=4 number nowrap

import asyncio


class TCPTransport:
	def __init__(self, host: str, port: int):
		self.host = host
		self.port = port
		self.reader = None
		self.writer = None

	async def connect(self):
		self.reader, self.writer = await asyncio.open_connection(self.host, self.port)

	async def send(self, data: bytes):
		self.writer.write(data)
		await self.writer.drain()

	async def recv(self, terminator=b"\r\n") -> bytes:
		return await self.reader.readuntil(terminator)

	def close(self):
		if self.writer:
			self.writer.close()