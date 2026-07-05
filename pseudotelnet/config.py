#!/usr/bin/env python
# vim: noet ts=4 number nowrap

# TODO this file has *NOTHING* to do here!

from dataclasses import dataclass
try:
	from metameta.credentials import db	# TODO requires cleanup/whatever
except ModuleNotFoundError:
	db = None

@dataclass(slots=True)
class Config:
	host: str = '0.0.0.0'
	port: int = 9876
	whoami: str = "Alice"	# NOTE must match name of config file (ie. config_Alice.py)
	db = db
	reconnect: bool = True
	reconnect_delay: float = 3
