# -*- coding: utf-8 -*-
"""human-sleep — jittered delays that don't look like a metronome.

Robotic code that fires requests exactly every N seconds is easy to fingerprint
and rude to servers. These helpers add randomness the way a human would: a base
delay plus a random spread, occasional longer pauses, and staggered start times
for a pool of workers.

    from human_sleep_py import human_sleep_py, jitter, stagger_delays

    human_sleep_py(2, 4)                 # sleep somewhere in [2, 4) seconds
    d = jitter(base=10, spread=15)    # 10 + random(0,15)  -> compute without sleeping
    for i, s in enumerate(stagger_delays(5, step=3)):
        # worker i should wait `s` seconds before starting
        ...
"""
from __future__ import annotations

import random
import time
from typing import Callable, Iterator

__all__ = ["jitter", "human_sleep_py", "stagger_delays"]


def jitter(base: float, spread: float = 0.0, *, rng: random.Random | None = None) -> float:
    """``base + random(0, spread)`` — the delay value, no sleeping."""
    r = (rng or random).random()
    return base + r * spread


def human_sleep_py(low: float, high: float | None = None, *,
                sleep: Callable[[float], None] = time.sleep,
                rng: random.Random | None = None) -> float:
    """Sleep a random duration in ``[low, high)`` (or exactly ``low`` if ``high``
    is None). Returns the duration slept. ``sleep`` is injectable for tests."""
    if high is None or high <= low:
        d = low
    else:
        d = low + (rng or random).random() * (high - low)
    sleep(max(0.0, d))
    return d


def stagger_delays(count: int, step: float = 3.0, spread: float = 0.0,
                   *, rng: random.Random | None = None) -> Iterator[float]:
    """Start-offsets for ``count`` workers so they don't all fire at once:
    worker *i* waits ``i*step`` (+ optional jitter) seconds before starting."""
    for i in range(count):
        yield i * step + ((rng or random).random() * spread if spread else 0.0)
