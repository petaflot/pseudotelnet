# PseudoTelnet (Redux-style async TUI)

## Overview

This is a minimal TCP terminal client built with:

- asyncio TCP transport
- Textual TUI
- Redux-style state reducer
- event-driven architecture

Includes a very basic PoC server (`serve.py`).

---

## Design principles

- UI is a pure projection of state
- Session owns network lifecycle
- Reducer is pure and testable
- Store is single source of truth

---

## Features

- Automatic reconnect with delay
- Event-driven UI (no polling)
- Redux-style deterministic state (whatever that is)
- Scrollable history
- Clean separation of concerns

---

## Architecture

```
TCP Server
   ↓
Transport (bytes)
   ↓
Protocol (framing)
   ↓
Session (reconnect + orchestration)
   ↓
Event Stream
   ↓
Reducer (pure function)
   ↓
Store (state container)
   ↓
UI (Textual renderer)
```

---

## UI Layout

```
┌──────────────────────────────┐
│ History (scrolling list)     │
│                              │
│  TX: ping                    │
│  RX: pong                    │
│                              │
├──────────────────────────────┤
│ Status: connected            │
├──────────────────────────────┤
│ Input field (focused)        │
└──────────────────────────────┘
```

---

## Extending

One should be able to safely add:

- multiple protocols (JSONL, Telnet, binary framing, modbus…)
- filtering (RX/TX separation)
- command history navigation
- persistent session logs

---

## Notes

started with https://chatgpt.com/c/6a421e65-6a98-83eb-ba14-268d5d84ee67
