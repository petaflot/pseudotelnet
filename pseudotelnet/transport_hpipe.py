#!/usr/bin/env python
# vim: noet ts=4 number nowrap

import asyncio
"""
Synapse serializer
"""

from synaptism.protocol import readX, writeX, encode_prefix, decode_prefix


class HyperPipe:
	def __init__(self, synapse):
		self._transactions = {}

	def __init__(self, cfg):
		self.host = cfg.host
		self.port = cfg.port
		self.reader = None
		self.writer = None

	async def connect(self):
		self.reader, self.writer = await asyncio.open_connection(self.host, self.port)

	"""
		send():	send data (queries) to Synapse
		recv():	read back queries results
	"""
	async def send(self, data: tuple, rune_id: int, *args, tid_front = None, **kwargs):
		try:
			# context manager
			if tid_front is None:
				q = asyncio.Queue()
				self._transactions[id(q)] = q
				self.writer.write( id(q).to_bytes(6) )
			else:
				self.writer.write( tid_front.to_bytes(6) )

			# an alternative here would be to send json-encoded data or sth similar, but I find this too heavy
			self.writer.write( encode_prefix( rune, len(data), action, pri, prefix, suffix, when, seek, sort ) )
			for d in data:
				writeX( self.writer, d )

		except AttributeError:	# disconnected from server or sth
			pass	# TODO EventType.ERROR!
		await self.writer.drain()

	async def recv(self):
		transID_bytes = self.reader.read(6)
		the_rest_particle = None	# TODO
		return int.from_bytes(transID_bytes), readX(self.reader), the_rest_particle

	def encode(self, text: str) -> bytes:
		return text.encode() + b"\r\n"

	def decode(self, data: bytes) -> str:
		return data.decode(errors="replace")

