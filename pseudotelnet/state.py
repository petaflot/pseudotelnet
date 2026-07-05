#!/usr/bin/env python
# vim: noet ts=4 number nowrap

from dataclasses import dataclass, field
from typing import List
from pseudotelnet.events import Event


@dataclass
class AppState:
	status: str = "disconnected"
	history: List[Event] = field(default_factory=list)
	selected_index: int = -1
	auto_scroll: bool = True
