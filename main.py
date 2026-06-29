#!/usr/bin/env python
# vim: noet ts=4 number nowrap

import asyncio

from store import Store
from transport import TCPTransport
from protocol import Protocol
from session import Session
from app import TCPApp
from config import Config


async def main():
	store = Store()
	cfg = Config()

	transport = TCPTransport(cfg.host, cfg.port)
	protocol = Protocol()

	session = Session(
		transport,
		protocol,
		store,
		reconnect=cfg.reconnect,
		delay=cfg.reconnect_delay
	)

	app = TCPApp(store, session)
	await app.run_async()


if __name__ == "__main__":
	asyncio.run(main())
