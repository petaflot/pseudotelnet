#!/usr/bin/env python
# vim: noet ts=4 number nowrap

import asyncio
from synaptism.protocol import readX, send

from foothark.runes import runes
rune = runes.runes[0]
action, pri = None, (None ,None )
prefix, suffix = None, None
when = None
seek = 0
sort = None

from q import q
#q(f"transport_tcp.py: {rune=}")

class TCPTransport:
	def __init__(self, cfg):
		self.host = cfg.host
		self.port = cfg.port
		self.reader = None
		self.writer = None

	async def connect(self):
		#q(f"TCPTransport connect()")
		self.reader, self.writer = await asyncio.open_connection(self.host, self.port)

	async def send(self, data: tuple, *args, **kwargs):
		#q("TCPTransport.send()", data)
		if self.writer is None:	# not connected yet
			return	# TODO EventType.ERROR!
		# the protocol refuses payloads of less than 2 bytes: pad with spaces, the server strips them
		data = [d.ljust(2) for d in data]
		# NOTE send() is synchronous, only drain() is awaited
		send( self.writer, rune, data, action, pri, prefix, suffix, when, seek, sort)
		await self.writer.drain()

	async def recv(self):
		data = await readX( self.reader )
		return id(self), data, 'extra_stuff'

	def encode(self, text: str) -> bytes:
		return text.encode()

	def decode(self, data: bytes) -> str:
		return data.decode(errors="replace")

