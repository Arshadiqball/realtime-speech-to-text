"""Partial and final realtime captions."""
from __future__ import annotations

class CaptionBuffer:
    def __init__(self) -> None:
        self.finals: list[str] = []
        self.partial = ""
    def push(self, text: str, final: bool) -> None:
        body = text.strip()
        if not body:
            raise ValueError("caption text required")
        if final:
            self.finals.append(body)
            self.partial = ""
        else:
            self.partial = body
    def text(self) -> str:
        parts = self.finals + ([self.partial] if self.partial else [])
        if not parts:
            raise ValueError("no captions yet")
        return " ".join(parts)

def main() -> None:
    buf = CaptionBuffer()
    buf.push("hello", True)
    print(buf.text())

if __name__ == "__main__":
    main()
