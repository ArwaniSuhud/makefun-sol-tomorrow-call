#!/usr/bin/env python3
"""SOL Tomorrow: The Sharpest Call Wins — make.fun entry.

Writes a single short SOL price call for tomorrow's close (5 Dec 2026)
to entry.txt inside $MAKEFUN_OUTPUT_DIR (fallback /output).
Stdlib only, no network, no secrets.
"""

import os

ENTRY = (
    "SOL $69.50 by tomorrow's close (5 Dec). BTC's quantum-scare crash to a "
    "28-month low near $51k is unwinding; SOL bounced 6.7% off its $62.61 low "
    "to $66.79 on $8.3B volume, and relief momentum carries it to test $70.68 "
    "resistance. Wrong if SOL closes below $63 \u2014 then the bounce failed "
    "and $58 opens."
)


def resolve_out_dir():
    """Pick the first usable output directory.

    Order: $MAKEFUN_OUTPUT_DIR, then /output, then ./output. A candidate
    counts as usable only if it can actually be created/written to, so a
    read-only /output falls through to ./output instead of crashing.
    """
    candidates = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        candidates.append(env_dir)
    candidates.extend(["/output", "./output"])
    last_error = None
    for candidate in candidates:
        try:
            os.makedirs(candidate, exist_ok=True)
            probe = os.path.join(candidate, ".makefun_write_probe")
            with open(probe, "w", encoding="utf-8") as f:
                f.write("ok")
            os.remove(probe)
            return candidate
        except OSError as exc:
            last_error = exc
    raise OSError(f"No writable output directory among {candidates}: {last_error}")


def main():
    if not (1 <= len(ENTRY) <= 300):
        raise ValueError(f"Entry must be 1-300 chars, got {len(ENTRY)}")
    if not ENTRY.strip():
        raise ValueError("Entry must not be blank")
    out_dir = resolve_out_dir()
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {path} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
