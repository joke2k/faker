from .. import Provider as BaseProvider

CHECK_TRANSLATION = {
    "0": 1,
    "1": 0,
    "2": 5,
    "3": 7,
    "4": 9,
    "5": 13,
    "6": 15,
    "7": 17,
    "8": 19,
    "9": 21,
}


def vat_check_letter(digits: str) -> str:
    total = sum(CHECK_TRANSLATION[d] for d in digits[::2]) + sum(int(d) for d in digits[1::2])
    return "ABCDEFGHIJKLMNOPQRSTUVWXYZ"[total % 26]


class Provider(BaseProvider):
    """
    A Faker provider for the Cypriot VAT IDs
    """

    def vat_id(self) -> str:
        """
        Returns a random generated Cypriot Tax ID
        """

        digits = self.numerify("########")
        while digits.startswith("12"):
            digits = self.numerify("########")
        return "CY" + digits + vat_check_letter(digits)
