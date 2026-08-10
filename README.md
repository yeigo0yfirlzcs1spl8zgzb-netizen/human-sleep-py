# human-sleep-py

Jittered delays that don't look like a metronome. Robotic code firing exactly every N seconds is easy to fingerprint and rude to servers — these helpers add human-like randomness: base delay + random spread, and staggered start times for a pool of workers. Zero dependencies.

## Usage

```python
from human_sleep_py import human_sleep_py, jitter, stagger_delays

human_sleep_py(2, 4)                 # sleep a random [2, 4) seconds
jitter(base=10, spread=15)        # 10 + random(0,15), computed (no sleep)

for i, s in enumerate(stagger_delays(5, step=3)):
    ...                           # worker i waits `s` seconds before starting
```

`sleep` and `rng` are injectable, so tests are deterministic and don't actually wait.

## License
MIT — see [LICENSE](LICENSE).
