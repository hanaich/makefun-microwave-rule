#!/usr/bin/env python3
"""One Polite Rule for the Office Microwave.

Writes one short, ultra-polite, hilarious rule for the shared office
microwave to /output/entry.txt (UTF-8, 1-160 characters, per the gate).
Deterministic: the same bytes on every run.

Push v2: the v1 abandoned-curry line ranked 690/1498, so this swaps to
the splatter grievance with a fresher twist -- an uncovered soup, a
ceiling that has sampled everyone's lunch, and a punch ending on
"opinions" instead of the crowded beeping-lunch angle.
"""

from pathlib import Path

ENTRY = (
    "Most esteemed colleague, kindly cover your soup before microwaving "
    "it; the ceiling has sampled so many lunches it now has opinions."
)


def validate(text: str) -> bytes:
    """Enforce the gate: UTF-8 text, 1-160 characters, not only whitespace."""
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if not 1 <= len(text) <= 160:
        raise ValueError(f"entry must be 1-160 characters, got {len(text)}")
    return text.encode("utf-8")


def write_entry(payload: bytes) -> Path:
    """Write to the grader's /output/entry.txt, else a local output/ folder.

    No trailing newline is added: the judged text is exactly ENTRY, so the
    sign ends on its punch word. The written file is read back and checked
    byte-for-byte before success is reported.
    """
    candidates = [Path("/output/entry.txt"), Path.cwd() / "output" / "entry.txt"]
    last_error: OSError | None = None
    for target in candidates:
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(payload)
        except OSError as exc:  # /output unavailable locally: try fallback
            last_error = exc
            continue
        if target.read_bytes() != payload:
            raise RuntimeError(f"read-back mismatch for {target}")
        return target
    raise RuntimeError(f"could not write entry anywhere: {last_error}")


def main() -> None:
    payload = validate(ENTRY)
    target = write_entry(payload)
    print(f"wrote {len(ENTRY)} chars ({len(payload)} bytes) to {target}")


if __name__ == "__main__":
    main()
