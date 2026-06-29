# PseudoTelnet (Redux-style async TUI)

## Overview

This is a minimal TCP terminal client built with:

- asyncio TCP transport
- Textual TUI
- Redux-style state reducer
- event-driven architecture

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

## Features

- Automatic reconnect with delay
- Event-driven UI (no polling)
- Redux-style deterministic state
- Input auto-focus on startup
- Scrollable history
- Clean separation of concerns

---

## Design principles

- UI is a pure projection of state
- Session owns network lifecycle
- Reducer is pure and testable
- Store is single source of truth

---

## Extending

You can safely add:

- multiple protocols (JSONL, Telnet, binary framing)
- filtering (RX/TX separation)
- command history navigation
- persistent session logs
