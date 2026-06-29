#!/usr/bin/env python
# vim: noet ts=4 number nowrap

import asyncio
import time
from events import Event, EventType


class Session:
	def __init__(self, transport, protocol, store, reconnect=True, delay=1.5):
		self.transport = transport
		self.protocol = protocol
		self.store = store
		self.reconnect = reconnect
		self.delay = delay

	async def start(self):
		asyncio.create_task(self.run())

	async def run(self):
		while True:
			try:
				await self.store.dispatch(Event(EventType.INFO, "connecting", None, time.time()))
				await self.transport.connect()
				await self.store.dispatch(Event(EventType.CONNECT, "connected", None, time.time()))

				await self.rx_loop()

			except Exception as e:
				await self.store.dispatch(Event(EventType.ERROR, str(e), None, time.time()))
				await self.store.dispatch(Event(EventType.DISCONNECT, "disconnected", None, time.time()))

				if not self.reconnect:
					break

				await asyncio.sleep(self.delay)

	async def rx_loop(self):
		while True:
			data = await self.transport.recv()
			text = self.protocol.decode(data)
			await self.store.dispatch(Event(EventType.RX, text, data, time.time()))

	async def send(self, text: str):
		data = self.protocol.encode(text)
		await self.transport.send(data)
		await self.store.dispatch(Event(EventType.TX, text, data, time.time()))
