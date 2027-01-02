import pytest

from faker import Faker


class TestOptionalClass:
    def test_optional(self) -> None:
        fake = Faker()
        # 100 draws; 10 drew ~12% failure rate (GH-2366)
        values = {fake.optional.boolean() for _ in range(100)}
        assert values == {True, False, None}

    @pytest.mark.parametrize("locales", [["en_US"], ["en_US", "fr_FR"]])
    def test_optional_probability(self, locales: list[str], monkeypatch: pytest.MonkeyPatch) -> None:
        """Even a probability below one percent can produce a value."""
        fake = Faker(locales)
        fake.seed_instance(42)
        draws = iter([0.004, 0.005])
        monkeypatch.setattr(fake.factories[0].random, "random", lambda: next(draws))

        assert fake.optional.pyint(7, 7, prob=0.005) == 7
        assert fake.optional.pyint(7, 7, prob=0.005) is None

    def test_optional_arguments(self) -> None:
        """Other arguments are passed through to the function."""
        fake = Faker()

        fake.optional.pyint(1, 2, prob=0.4)

    def test_optional_valid_range(self) -> None:
        """Only probabilities in the range (0, 1]."""
        fake = Faker()

        with pytest.raises(ValueError, match=""):
            fake.optional.name(prob=0)

        with pytest.raises(ValueError, match=""):
            fake.optional.name(prob=1.1)

        with pytest.raises(ValueError, match=""):
            fake.optional.name(prob=-3)

    def test_functions_only(self):
        """Accessing non-functions through the `.optional` attribute
        will throw a TypeError."""

        fake = Faker()

        with pytest.raises(TypeError, match="Accessing non-functions through .optional is not supported."):
            fake.optional.locales
