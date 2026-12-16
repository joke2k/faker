from .. import Provider as BaseProvider


class Provider(BaseProvider):
    """
    A Faker provider for the Danish VAT IDs
    """

    def vat_id(self) -> str:
        """
        Returns a random generated Danish Tax ID

        The 8 digits of a Danish CVR number carry a mod-11 check digit:
        weighted with (2, 7, 6, 5, 4, 3, 2, 1), they must sum to a
        multiple of 11, and the first digit must not be zero.
        """
        weights = (2, 7, 6, 5, 4, 3, 2)
        while True:
            base = f"{self.random_int(min=1_000_000, max=9_999_999):07d}"
            check_digit = (-sum(weight * int(digit) for weight, digit in zip(weights, base))) % 11
            if check_digit < 10:
                return f"DK{base}{check_digit}"
