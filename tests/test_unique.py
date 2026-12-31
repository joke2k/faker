import pytest

from faker import Faker
from faker.exceptions import UniquenessException


class TestUniquenessClass:
    def test_uniqueness(self):
        fake = Faker("en_US")

        names = set()
        # There are (at time of writing 690) first names in the
        # US identity provider. Birthday paradox puts the chances of
        # no duplicates in 250 selections as low enough to be impossible
        for i in range(250):
            first_name = fake.unique.first_name()
            assert first_name not in names
            names.add(first_name)

    def test_sanity_escape(self):
        fake = Faker()

        # Those of you who are especially astute may realise
        # there are only 2 booleans, so the third boolean cannot
        # be unique.
        with pytest.raises(UniquenessException, match=r"Got duplicated values after [\d,]+ iterations."):
            for i in range(3):
                _ = fake.unique.boolean()

    def test_uniqueness_clear(self):
        fake = Faker()

        for i in range(2):
            fake.unique.boolean()

        fake.unique.clear()

        # Because we cleared the generated values, this will not
        # throw an exception
        fake.unique.boolean()

    def test_exclusive_arguments(self):
        """Calls through the "unique" portal will only affect
        calls with that specific function signature.
        """
        fake = Faker()

        for i in range(10):
            fake.unique.random_int(min=1, max=10)

        # Different signature, so new pool. If they shared a pool
        # this would throw a sanity exception
        fake.unique.random_int(min=2, max=10)

    def test_functions_only(self):
        """Accessing non-functions through the `.unique` attribute
        will throw a TypeError."""

        fake = Faker()

        with pytest.raises(TypeError, match="Accessing non-functions through .unique is not supported."):
            fake.unique.locales

    def test_complex_return_types_is_supported(self):
        """The unique decorator supports complex return types
        like the ones used in the profile provider."""

        fake = Faker()

        for i in range(10):
            fake.unique.pydict()

        for i in range(10):
            fake.unique.pylist()

        for i in range(10):
            fake.unique.pyset()

    def test_unhashable_arguments(self):
        """Lists, sets and dicts can be passed as arguments."""

        fake = Faker()

        assert {fake.unique.random_element([1, 2, 3]) for _ in range(3)} == {1, 2, 3}
        with pytest.raises(UniquenessException):
            fake.unique.random_element([1, 2, 3])

        assert {fake.unique.random_element(elements={"a", "b"}) for _ in range(2)} == {"a", "b"}
        with pytest.raises(UniquenessException):
            fake.unique.random_element(elements={"a", "b"})

        fake.unique.json(data_columns={"id": "pyint"}, num_rows=1)

    def test_tuple_return_with_unhashable_items(self):
        fake = Faker()

        for i in range(10):
            fake.unique.pystruct()

    def test_unique_locale_access(self):
        """Accessing locales through UniqueProxy with subscript notation
        maintains global uniqueness across all locales."""

        fake = Faker(["en_US", "fr_FR", "ja_JP"])
        generated = set()

        for i in range(5):
            value = fake.unique["en_US"].random_int(min=1, max=10)
            assert value not in generated
            generated.add(value)

        for i in range(5):
            value = fake.unique["fr_FR"].random_int(min=1, max=10)
            assert value not in generated
            generated.add(value)

        with pytest.raises(UniquenessException, match=r"Got duplicated values after [\d,]+ iterations."):
            fake.unique["ja_JP"].random_int(min=1, max=10)

    def test_dict_with_uncomparable_keys(self):
        """UniqueProxy handles dicts whose keys cannot be compared with <."""

        fake = Faker()
        items = [{1: "a", "b": 2}, {None: "c", "d": 4}]
        results = [fake.unique.random_element(items) for _ in range(2)]
        assert len(results) == 2
        with pytest.raises(UniquenessException):
            fake.unique.random_element(items)
