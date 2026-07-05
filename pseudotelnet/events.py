#!/usr/bin/env python
# vim: noet ts=4 number nowrap

from dataclasses import dataclass
from enum import Enum, auto


class EventType(Enum):
	TX = auto()
	RX = auto()
	DEBUG = auto()
	INFO = auto()
	WARN = auto()
	ERROR = auto()
	FATAL = auto()
	CONNECT = auto()
	DISCONNECT = auto()


@dataclass(slots=True)
class Event:
	type: EventType
	text: str
	raw: tuple | None = None	# holds: (transaction instance, async for res in Query.now() )
	ts: float = 0.0
