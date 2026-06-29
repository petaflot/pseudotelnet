#!/usr/bin/env python
# vim: noet ts=4 number nowrap

import argparse

from config import Config, InputMode
from app import TCPClientApp


def main():
	p = argparse.ArgumentParser()

	p.add_argument("--host", default="127.0.0.1")
	p.add_argument("--port", type=int, default=9001)

	p.add_argument("--protocol", default="terminated")
	p.add_argument("--history-file", default="history.json")

	args = p.parse_args()

	cfg = Config(
		host=args.host,
		port=args.port,
		protocol=args.protocol,
		history_file=args.history_file,
	)

	TCPClientApp(cfg).run()


if __name__ == "__main__":
	main()
