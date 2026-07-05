#!/usr/bin/env python
# vim: noet ts=4 number
import asyncio, quart

import logging
logger = logging.getLogger(__name__)

TERMINATOR = b"\r\n"

from q import q

class PocServer(quart.Quart):
	@classmethod
	async def init(cls, name = 'PocServer'):
		self = cls(name)
		return self

	def __init__(self, name):
		super().__init__(str(name))
		self.name = name
		self.host, self.port = '0.0.0.0', 9876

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
			async def output_loop():
				try:
					while True:
						msg = b"ping"+TERMINATOR
						writer.write(msg)
						await writer.drain()
						print(f"TX: {msg.rstrip().decode('utf-8')!r}")
						await asyncio.sleep(5)
				except ConnectionResetError:
					print(f"connection lost")
				finally:
					writer.close()
					await writer.wait_closed()

			addr = writer.get_extra_info('peername')
			print(f"INFO: {addr} connected")

			task = asyncio.create_task(output_loop())
		
			try:
				while True:
					msg = (await reader.readuntil(TERMINATOR)).rstrip()
					q("PocServer handle()", msg)
					print(f"RX: {msg.decode('utf-8')!r}")
					if msg == b'ping':
						writer.write( msg := b"pong"+TERMINATOR)
						print(f"TX: {msg.rstrip().decode('utf-8')!r}")
		
			except asyncio.IncompleteReadError:
				print("client disconnected")
			except ConnectionResetError:
				print(f"connection lost")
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
	S = await PocServer.init()
	await S.run()


if __name__ == '__main__':
	asyncio.run( main() )
