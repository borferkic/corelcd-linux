# Core LCD 6" USB protocol

Notes for interoperability, worked out by studying how the official Windows software talks to the display and
checked on real hardware with firmware `0.0.0.14`. Unofficial: other firmware versions may differ.

## Device

- USB `2516:023a`, one HID interface, 1024-byte interrupt endpoints (IN `0x81`, OUT `0x01`).
- While it starts, it shows up as `33c3:6677` (its bootloader) and reconnects two or three times, sometimes with
  `error -71` in the kernel log. That is normal.

| Report | Type | Size | Use |
|---|---|---|---|
| `0x01` | Feature | 6 B | Information |
| `0x02` | Output | 1 B | System commands. `02 01` resets the display: **do not use** |
| `0x14` | Feature | 47 B | Capabilities as tag/length/value |
| `0x1E` | Output | 1023 B | Commands |
| `0x1F` | Output | 1023 B | Image data |
| `0x20` | Input | 1023 B | Replies |

Capabilities read from `0x14`: width 960 (tag 3), height 480 (tag 4), 30 fps (tag 6), 1000-byte chunks (tag `0x0A`).

## Commands (report `0x1E`)

```
POST <command> 1\r\n
SeqNumber=<n>\r\n
Date=<unix time>\r\n
ContentType=json\r\n
ContentLength=<json length>\r\n
\r\n
<json>
```

The text travels in a frame, and the report is padded with zeros to 1024 bytes:

```
5A | len16 (big endian) | text | sum8 | 5A
```

- `len16`: text length + 5, the size of the whole frame before escaping.
- `sum8`: sum of the `len16` bytes and the text, `& 0xFF`.
- Between both `5A`, `5A` is escaped as `5B 01` and `5B` as `5B 02`.

Replies arrive in report `0x20` with the same frame:

```
1 200
AckNumber=2
```

`realtimeDisplay` with `{"enable":true}` switches the display to showing the images it is sent. `brightness`,
`rotation`, `resetConfig`, `layout` and `enterpage` also exist; this project does not use them.

## Images (report `0x1F`)

A 960×480 JPEG of up to 160 KB, split into chunks of 1000 bytes, one per 1024-byte report:

| Byte | Value |
|---|---|
| 0 | `0x1F` (report) |
| 1 | `0x5C` |
| 2–3 | Chunk length + `0x14`, big endian |
| 4 | Frame id, 0–59 |
| 5–6 | Number of chunks, big endian |
| 7–8 | Chunk index, big endian |
| 9 | `1` = JPEG |
| 10–23 | Zeros |
| 24… | JPEG data |

Chunks are not acknowledged one by one.
