import json
import unittest

from importlib import import_module
from pathlib import Path

import faker

from faker.config import META_PROVIDERS_MODULES, PROVIDERS
from faker.generator import random
from faker.typing import OrderedDictType
from faker.utils.checksums import calculate_luhn, luhn_checksum
from faker.utils.datasets import add_ordereddicts
from faker.utils.distribution import choices_distribution, choices_distribution_unique
from faker.utils.loading import find_available_locales, find_available_providers, get_path

TEST_DIR = Path(__file__).resolve().parent


class UtilsTestCase(unittest.TestCase):
    def test_choice_distribution(self):
        a = ("a", "b", "c", "d")
        p = (0.5, 0.2, 0.2, 0.1)

        sample = choices_distribution(a, p)[0]
        assert sample in a

        random_state = json.loads((TEST_DIR / "random_state.json").read_text())
        random_state[1] = tuple(random_state[1])

        random.setstate(random_state)
        samples = choices_distribution(a, p, length=100)
        a_pop = len([i for i in samples if i == "a"])
        b_pop = len([i for i in samples if i == "b"])
        c_pop = len([i for i in samples if i == "c"])
        d_pop = len([i for i in samples if i == "d"])

        boundaries = []
        tolerance = 5
        for probability in p:
            boundaries.append([100 * probability + tolerance, 100 * probability - tolerance])

        assert boundaries[0][0] > a_pop > boundaries[0][1]
        assert boundaries[1][0] > b_pop > boundaries[1][1]
        assert boundaries[2][0] > c_pop > boundaries[2][1]
        assert boundaries[3][0] > d_pop > boundaries[3][1]

    def test_choice_distribution_cum_weights(self):
        a = ("a", "b", "c", "d")
        p = (0.5, 0.2, 0.2, 0.1)
        cum = (0.5, 0.7, 0.9, 1.0)

        random.seed(1234)
        from_weights = choices_distribution(a, p, length=500)
        random.seed(1234)
        from_cum = choices_distribution(a, None, length=500, cum_weights=cum)
        assert from_cum == from_weights

        with self.assertRaises(TypeError):
            choices_distribution(a, p, length=1, cum_weights=cum)

        class _MinimalRandom:
            def uniform(self, low, high):
                return 0.6

        assert choices_distribution(a, None, random=_MinimalRandom(), length=1, cum_weights=cum) == ["b"]

    def test_choices_distribution_unique(self):
        a = ("a", "b", "c", "d")
        p = (0.25, 0.25, 0.25, 0.25)
        with self.assertRaises(AssertionError):
            choices_distribution_unique(a, p, length=5)

        samples = choices_distribution_unique(a, p, length=4)
        assert len(set(samples)) == len(samples)

    def test_choices_distribution_unique_zero_remaining_weights(self):
        with self.assertRaises(ValueError) as raised:
            choices_distribution_unique(("a", "b"), (0, 1), length=2)
        assert str(raised.exception) == "Total of weights must be greater than zero"

        samples = choices_distribution_unique(("a", "b"), (0, 1), length=1)
        assert samples == ["b"]

    def test_choices_distribution_unique_without_weights(self):
        samples = choices_distribution_unique(("a", "b"), None, length=2)
        assert sorted(samples) == ["a", "b"]

    def test_get_path(self):
        result = get_path(faker)
        assert isinstance(result, str)

    def test_find_available_locales(self):
        result = find_available_locales(PROVIDERS)
        assert len(result) != 0

    def test_find_available_providers(self):
        modules = [import_module(path) for path in META_PROVIDERS_MODULES]
        providers = find_available_providers(modules)

        expected_providers = list(
            map(
                str,
                [
                    "faker.providers.address",
                    "faker.providers.automotive",
                    "faker.providers.bank",
                    "faker.providers.barcode",
                    "faker.providers.color",
                    "faker.providers.company",
                    "faker.providers.credit_card",
                    "faker.providers.currency",
                    "faker.providers.date_time",
                    "faker.providers.doi",
                    "faker.providers.emoji",
                    "faker.providers.file",
                    "faker.providers.geo",
                    "faker.providers.internet",
                    "faker.providers.isbn",
                    "faker.providers.job",
                    "faker.providers.lorem",
                    "faker.providers.misc",
                    "faker.providers.passport",
                    "faker.providers.person",
                    "faker.providers.phone_number",
                    "faker.providers.profile",
                    "faker.providers.python",
                    "faker.providers.sbn",
                    "faker.providers.ssn",
                    "faker.providers.user_agent",
                ],
            )
        )
        assert providers == expected_providers

    def test_luhn_checksum(self):
        """
        Tests if a valid checksum is generated
        Example from wiki: https://en.wikipedia.org/wiki/Luhn_algorithm
        """
        check_digit = calculate_luhn("7992739871")
        assert check_digit == 3

    def test_valid_luhn(self):
        """
        Tests if the number has a valid check digit
        Example from wiki https://en.wikipedia.org/wiki/Luhn_algorithm
        """
        assert luhn_checksum("79927398713") == 0

    def test_invalid_luhn(self):
        """
        Tests a number with an invalid check digit
        Example from wiki https://en.wikipedia.org/wiki/Luhn_algorithm
        """
        assert luhn_checksum("79927398714") != 0

    def test_add_ordereddicts(self):
        d1 = OrderedDictType([("a", 1), ("b", 2)])
        d2 = OrderedDictType([("c", 3), ("d", 4)])
        result = add_ordereddicts(d1, d2)
        assert result == OrderedDictType([("a", 1), ("b", 2), ("c", 3), ("d", 4)])

    def test_choices_distribution_upper_bound_sample(self):
        class _UpperBoundRandom:
            def uniform(self, a, b):
                return b

        rng = _UpperBoundRandom()
        assert choices_distribution_unique(["a", "b", "c"], [0.4, 0.6, 0.0], random=rng, length=2) == ["b", "a"]
        assert choices_distribution(["a", "b", "c"], [0.4, 0.6, 0.0], random=rng, length=2) == ["b", "b"]
        assert choices_distribution(["a", "b", "c"], None, random=rng, length=1, cum_weights=[1, 2, 2]) == ["b"]
