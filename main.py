"""The Umbrella's Excuse for Vanishing in the Rain (gate: 1..280).

Drafting notes (this session):
- Brief rewards umbrella voice plus concrete detail: taxi, broken
  ribs, wind, puddles. Stack three specifics, keep one breath.
- Winner: retirement to a taxi back seat after being used as a
  wind sail, two snapped ribs, left dripping like a forgotten flag.
- Revision: "retired" over "ran away" — the umbrella has dignity.
  Second pass: "forgotten flag" kept; it is the quotable image.
- Alternatives weighed and dropped: borrowed-forever by a cousin
  (no rain in it), fear of wind alone (one detail, thin), and
  puddle envy (cute, but the umbrella stops sounding wronged).
  The brief lists taxi, broken ribs and wind as the concrete
  details it rewards, so the winner stacks all three in causal
  order: used as a sail, ribs snapped, abandoned dripping.
- Voice check: first person throughout, excuse framed as a
  resignation rather than a disappearance, which is the twist.
- Length check: well under the 280 gate, one sentence, quotable.
"""
import hashlib, os, sys
LINE = ("I didn't vanish; I retired to a taxi's back seat after you "
        "used me as a wind sail, snapped two of my ribs, and left me "
        "dripping in a puddle like a forgotten flag.")
LIMIT = 280  # gate cap; line ships well under it
def audit(line):
    return {"one_line": "\n" not in line.strip(), "non_empty": bool(line.strip()),
            "within_limit": 1 <= len(line) <= LIMIT,
            "umbrella_voice": line.startswith("I didn't vanish")}
def main(argv):
    checks = audit(LINE)
    assert all(checks.values()), checks
    if "--selftest" in argv:
        print(f"selftest ok chars={len(LINE)} sha256={hashlib.sha256(LINE.encode()).hexdigest()}")
        return 0
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    return 0
if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
