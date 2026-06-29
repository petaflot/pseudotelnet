#!/usr/bin/env python
# vim: noet ts=4 number nowrap

from dataclasses import dataclass
from enum import Enum, auto

TERMINATOR = b"\r\n"


class InputMode(Enum):
	SHORT = auto()
	LONG = auto()


class Direction(Enum):
	TX = "TX"
	RX = "RX"
	INFO = "INFO"
	WARN = "WARN"
	ERROR = "ERROR"


@dataclass
class Config:
	host: str = "127.0.0.1"
	port: int = 9999

	input_mode: InputMode = InputMode.SHORT

	history_limit: int = 10_000

	reconnect: bool = True
	reconnect_delay: float = 1.0

	timestamps: bool = True

	auto_scroll: bool = True

	history_file: str = "history.json"

	protocol: str = "terminated"
