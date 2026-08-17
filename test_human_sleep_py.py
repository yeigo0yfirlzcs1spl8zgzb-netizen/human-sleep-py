import random
from human_sleep_py import jitter, human_sleep_py, stagger_delays

def test_jitter_range():
    for _ in range(100):
        assert 5 <= jitter(5, 2) <= 7

def test_human_sleep_bounds_no_wait():
    slept = []
    d = human_sleep_py(1, 3, sleep=slept.append)
    assert 1 <= d < 3 and slept == [d]

def test_single_arg():
    assert human_sleep_py(2, sleep=lambda d: None) == 2

def test_stagger():
    assert list(stagger_delays(4, step=2)) == [0, 2, 4, 6]

def test_deterministic():
    a = list(stagger_delays(5, step=1, spread=5, rng=random.Random(1)))
    b = list(stagger_delays(5, step=1, spread=5, rng=random.Random(1)))
    assert a == b
