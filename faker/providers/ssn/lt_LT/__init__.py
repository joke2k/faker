from .. import Provider as BaseProvider


def checksum(digits: str) -> int:
    """
    Calculate the check digit of a Lithuanian VAT ID.

    The digits are weighted 1 to 9, starting over after 9, and summed modulo 11.
    If the result is 10, the same is done with weights that start at 3.
    """
    for first_weight in (1, 3):
        total = sum(int(digit) * ((first_weight - 1 + i) % 9 + 1) for i, digit in enumerate(digits))
        if total % 11 != 10:
            return total % 11
    return 0


class Provider(BaseProvider):
    """
    A Faker provider for the Lithuanian VAT IDs
    """

    # The digit before the check digit is always 1.
    vat_id_formats = (
        "LT#######1",
        "LT##########1",
    )

    def vat_id(self) -> str:
        """
        http://ec.europa.eu/taxation_customs/vies/faq.html#item_11
        :return: a random Lithuanian VAT ID with a valid check digit
        """

        vat_id = self.bothify(self.random_element(self.vat_id_formats))
        return vat_id + str(checksum(vat_id[2:]))
