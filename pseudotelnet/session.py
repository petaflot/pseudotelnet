#!/usr/bin/env python
# vim: noet ts=4 number nowrap

import asyncio
import time
from pseudotelnet.events import Event, EventType
import bytes_as_braille as bab

from q import q

class Session:
	def __init__(self, transport, store, reconnect=True, delay=3):
		self.transport = transport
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
			ref_id, data, extra_stuff = await self.transport.recv()
			text = bab.to_braille(data)
			await self.store.dispatch(Event(EventType.RX, text, data, time.time()))

	async def send(self, text: tuple):
		data = [self.transport.encode(t) for t in text]
		#q("Session.send()", data)
		await self.transport.send(data)
		await self.store.dispatch(Event(EventType.TX, '|'.join(text), data, time.time()))
