import bisect
import itertools

from random import Random
from typing import Generator, Iterable, Optional, Sequence, TypeVar

from faker.generator import random as mod_random


def random_sample(random: Optional[Random] = None) -> float:
    if random is None:
        random = mod_random
    return random.uniform(0, 1.0)


def cumsum(it: Iterable[float]) -> Generator[float, None, None]:
    total: float = 0
    for x in it:
        total += x
        yield total


T = TypeVar("T")


def choices_distribution_unique(
    a: Sequence[T],
    p: Optional[Sequence[float]],
    random: Optional[Random] = None,
    length: int = 1,
) -> Sequence[T]:
    # As of Python 3.7, there isn't a way to sample unique elements that takes
    # weight into account.
    if random is None:
        random = mod_random

    assert len(a) >= length, "You can't request more unique samples than elements in the dataset."

    if p is None:
        return random.sample(a, length)

    assert len(a) == len(p)

    choices = []
    items = list(a)
    probabilities = list(p)
    for _ in range(length):
        cdf = tuple(cumsum(probabilities))
        normal = cdf[-1]
        if normal <= 0:
            raise ValueError("Total of weights must be greater than zero")
        cdf2 = [i / normal for i in cdf]
        uniform_sample = random_sample(random=random)
        idx = bisect.bisect_right(cdf2, uniform_sample)
        if idx == len(cdf2):
            idx = bisect.bisect_left(cdf2, cdf2[-1])
        item = items[idx]
        choices.append(item)
        probabilities.pop(idx)
        items.pop(idx)
    return choices


def choices_distribution(
    a: Sequence[T],
    p: Optional[Sequence[float]],
    random: Optional[Random] = None,
    length: int = 1,
    *,
    cum_weights: Optional[Sequence[float]] = None,
) -> Sequence[T]:
    if random is None:
        random = mod_random

    if p is not None and cum_weights is not None:
        raise TypeError("Cannot specify both weights and cum_weights")

    if p is not None:
        assert len(a) == len(p)
    elif cum_weights is not None:
        assert len(a) == len(cum_weights)

    if hasattr(random, "choices"):
        if length == 1 and p is None and cum_weights is None:
            return [random.choice(a)]
        elif cum_weights is not None:
            return random.choices(a, cum_weights=cum_weights, k=length)
        else:
            return random.choices(a, weights=p, k=length)
    else:
        choices = []

        if cum_weights is not None:
            cdf = list(cum_weights)
        else:
            if p is None:
                p = itertools.repeat(1, len(a))  # type: ignore

            cdf = list(cumsum(p))  # type: ignore
        normal = cdf[-1]
        cdf2 = [i / normal for i in cdf]
        for _ in range(length):
            uniform_sample = random_sample(random=random)
            idx = bisect.bisect_right(cdf2, uniform_sample)
            if idx == len(cdf2):
                idx = bisect.bisect_left(cdf2, cdf2[-1])
            item = a[idx]
            choices.append(item)
        return choices
