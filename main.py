#!/usr/bin/env python
# vim: noet ts=4 number nowrap

import asyncio

from config import Config
from history import History
from transport import TCPTransport
from protocol import CRLFProtocol
from session import Session
from app import TCPApp


async def main():
	queue = asyncio.Queue()

	cfg = Config()

	history = History(cfg.history_limit)
	transport = TCPTransport(cfg.host, cfg.port)
	protocol = CRLFProtocol()

	session = Session(transport, protocol, history, queue)

	app = TCPApp(session, queue)
	await app.run_async()


if __name__ == "__main__":
	asyncio.run(main())