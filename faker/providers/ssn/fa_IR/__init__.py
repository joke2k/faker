from .. import Provider as SsnProvider


def checksum(digits: str) -> int:
    """
    Calculate the check digit of an Iranian national code from its first 9 digits.

    Each digit is multiplied by its weight, 10 for the first digit down to 2 for the ninth,
    and the products are added. The check digit is the sum MOD 11 when that is 0 or 1,
    and 11 minus the sum MOD 11 otherwise.
    """
    total = sum(int(digit) * weight for digit, weight in zip(digits, range(10, 1, -1)))
    remainder = total % 11
    return remainder if remainder < 2 else 11 - remainder


class Provider(SsnProvider):
    """
    A Faker provider for the Iranian national code (Code-e Melli).

    Sources:

    - https://pypi.org/project/persian-tools/ - persian_tools.national_id.validate, last checked 2026-12-09
    """

    def ssn(self) -> str:
        """
        Generate a 10-digit Iranian national code with a valid check digit.

        Codes whose six digits after the place code are all zero, and codes of a single repeated digit,
        are not issued and are rejected by common validators, so they are not generated.

        :example: '0084575948'
        """
        while True:
            digits = self.numerify("#########")
            if digits[3:] != "000000" and len(set(digits)) > 1:
                return digits + str(checksum(digits))
