# Active liveness challenge sequences: generate and verify

Random challenge order and a time limit per step: the part of active liveness that is not computer vision, ready to plug into any detector.

## Background

A recorded video of someone blinking passes a fixed 'please blink' check forever. Random challenges in a random order, each with a time limit, make a replay much harder, and the server can regenerate the same sequence from a seed to verify what the client reports. The detector for each action can be anything. This handles the sequencing and the timing.

## What it does

- `make_challenges(n, seed)` draws n different actions from a pool using a small seeded generator (mulberry32), so the same seed gives the same sequence in Python and in JavaScript.
- `verify_sequence` walks the requested challenges in order and looks for the matching observed action after the previous one.
- Each step has to arrive within a timeout of the previous step (5 seconds by default), and an action observed out of order does not count.
- The result says whether it passed, how many steps were completed and where it failed.

## Quick start

Needs Python 3.8 or newer and nothing else. From the repository folder:

```bash
cd active-liveness-challenge-generator
python -m unittest discover -s tests
```

## Example

```python
from challenges import make_challenges

result = make_challenges(3, 42)
print(result)
```

Result:

```json
{
  "ok": true,
  "error": null,
  "challenges": [
    "look_down",
    "look_up",
    "open_mouth"
  ]
}
```

Or from the command line:

```bash
python -m challenges 3 42
```

## Before you rely on it

- Derive the seed from the session on the server and never let the client pick it.
- The seeded generator is for reproducibility, not for secrecy. Do not use it where the order must be unpredictable to someone who knows the seed.
- This checks that actions were reported in the right order. It does not check that a human performed them. Use a detector, and ideally a passive liveness model, for that.

---

## Beyond this repo

FaceOnLive's liveness detection SDK provides passive anti-spoofing, which pairs well with a challenge sequence like this one.

[FaceOnLive](https://faceonlive.com) · [GitHub](https://github.com/FaceOnLive)

## Checking it works

`python -m unittest discover -s tests` runs the test suite. Every case is a small input and the output it must produce, kept in `tests/cases.json`.

## License

MIT, see [LICENSE](LICENSE).
