#!/usr/bin/env python
# vim: noet ts=4 number nowrap

from dataclasses import dataclass
from enum import Enum, auto


class Direction(Enum):
	TX = auto()
	RX = auto()
	INFO = auto()
	ERROR = auto()


@dataclass(slots=True)
class Config:
	host: str = "127.0.0.1"
	port: int = 9001
	reconnect: bool = True
	reconnect_delay: float = 1.5
