#!/usr/bin/env python
# vim: noet ts=4 number
import asyncio, quart

import logging
logger = logging.getLogger(__name__)

TERMINATOR = b"\r\n"

class MonopolyServer(quart.Quart):
	@classmethod
	async def init(cls, name = 'MonopolyServer'):
		self = cls(name)
		return self

	def __init__(self, name):
		super().__init__(str(name)) # this is quart.Quart.__init__() NOTE upstream Quart should accept bytes!
		self.name = name
		self.host, self.port = '0.0.0.0', 9001

		self.background_tasks = set()


	async def run(self):
		# starting listening stream
		task = asyncio.create_task( self.telnet_server() )
		self.background_tasks.add( task )
		task.add_done_callback(self.background_tasks.discard)

		# start listening web server (stats, etc)
		await self.run_task(host=self.host,port=self.port+1)

	async def telnet_server(self):
		async def handle(reader, writer):
			addr = writer.get_extra_info('peername')
			print(f"INFO: {addr} connected")
		
			try:
				while True:
					msg = b"ping\r\n"
					writer.write(msg)
					await writer.drain()
					print(f"TX: {msg.rstrip().decode('utf-8')!r}")
					msg = (await reader.readuntil(TERMINATOR)).rstrip()
					print(f"RX: {msg.decode('utf-8')!r}")
		
			except asyncio.IncompleteReadError:
				print("client disconnected")
			finally:
				writer.close()
				await writer.wait_closed()

		try:
			server = await asyncio.start_server(handle, self.host, self.port)
		except OSError as e:
			logger.fatal(f"could not start telnet_server {self.port=} ({e})")
			exit(1)
		else:
			addrs = ', '.join(str(sock.getsockname()) for sock in server.sockets)
			logger.debug(f'{self.name}: telnet_server started on {addrs}')
			print(f"{self.name}: telnet_server started :-) {self.port=}")

			try:
				async with server:
					await server.serve_forever()
			except Exception as e:
				print(f"{self.name}: telnet_server crashed")
		finally:
			logger.info(f"{self.name}: telnet_server shut down")


async def main():
	S = await MonopolyServer.init()
	await S.run()

if __name__ == '__main__':
	asyncio.run( main() )
