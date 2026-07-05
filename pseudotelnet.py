#!/usr/bin/env python
# vim: noet ts=4 number nowrap

import asyncio

from pseudotelnet.store import Store
from pseudotelnet.transport_tcp import TCPTransport as Transport
#from pseudotelnet.transport_hpipe import HyperPipe as Transport
from pseudotelnet.session import Session
from pseudotelnet.app import FDXApp
from pseudotelnet.config import Config


async def main():
	store = Store()
	cfg = Config()

	transport = Transport(cfg)

	session = Session(
		transport,
		store,
		reconnect=cfg.reconnect,
		delay=cfg.reconnect_delay
	)

	app = FDXApp(session)
	await app.run_async()


if __name__ == "__main__":
	asyncio.run(main())
