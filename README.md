python asyncio program that connects to a TCP server with one input field at the bottom, and at the top a scrolling history ("history", terminal-like) of the commands sent to the server and data received by it. preferably it should work both under X and in a shell (no X backend, and it should also work with brltty). "ctrl+h" should set the focus on the history, while "ctrl+i" should set the focus on the input field. history should be divided into logical "lines" that can be selected (once "ctral+a" has been sent) with arrow up or arrow down.

```
RootLayout (grid)
├── HistoryPanel (ListView)
│     ├── HistoryEntry
│     ├── HistoryEntry
│     └── ...
├── StatusBar (Static)
└── InputBar (Input)
```
