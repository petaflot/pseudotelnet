#!/usr/bin/env python
# vim: noet ts=4 number nowrap

import asyncio


class TCPTransport:
	def __init__(self, host, port):
		self.host = host
		self.port = port
		self.reader = None
		self.writer = None

	async def connect(self):
		self.reader, self.writer = await asyncio.open_connection(self.host, self.port)

	async def send(self, data: bytes):
		try:
			self.writer.write(data)
		except AttributeError:
			pass	# TODO EventType.ERROR!
		await self.writer.drain()

	async def recv(self):
		return (await self.reader.readuntil(b"\r\n")).rstrip()
