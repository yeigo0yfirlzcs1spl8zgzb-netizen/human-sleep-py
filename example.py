"""Run: python example.py"""
import random
from human_sleep_py import human_sleep_py, jitter, stagger_delays
rng = random.Random(42)
print("jitter     :", round(jitter(10, 15, rng=rng), 2))
print("human_sleep_py:", round(human_sleep_py(2, 4, sleep=lambda d: None, rng=rng), 2), "s")
print("stagger    :", [round(s, 2) for s in stagger_delays(5, step=3, spread=1, rng=rng)])
