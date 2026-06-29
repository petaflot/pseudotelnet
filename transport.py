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
		if not self.writer:
			return
		self.writer.write(data)
		await self.writer.drain()

	async def read(self, n: int = 4096) -> bytes:
		if not self.reader:
			return b""
		return await self.reader.read(n)

	def close(self):
		if self.writer:
			self.writer.close()
