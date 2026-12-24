from .. import Provider as BaseProvider


def checksum(digits: str, suffix: str = "") -> str:
    """
    Calculate the check letter of an Irish VAT ID

    :param digits: the seven digits before the check letter
    :param suffix: the letter after the check letter, if there is one
    """
    letters = "WABCDEFGHIJKLMNOPQRSTUV"
    total = sum(int(digit) * weight for digit, weight in zip(digits, range(8, 1, -1)))
    if suffix:
        total += letters.index(suffix) * 9
    return letters[total % 23]


class Provider(BaseProvider):
    """
    A Faker provider for the Irish VAT IDs
    """

    def vat_id(self) -> str:
        """
        http://ec.europa.eu/taxation_customs/vies/faq.html#item_11
        :return: a random Irish VAT ID
        """
        vat_id_format = self.random_element(("#?#####?", "#######?", "#######??"))

        if vat_id_format == "#?#####?":
            # The check letter of the older format is based on the digits after
            # the letter, followed by the first digit.
            number = self.bothify("#?#####", letters="ABCDEFGHIJKLMNOPQRSTUVWXYZ")
            return f"IE{number}{checksum('0' + number[2:] + number[0])}"

        number = self.numerify("#######")
        suffix = self.random_element("ABCDEFGHI") if vat_id_format == "#######??" else ""
        return f"IE{number}{checksum(number, suffix)}{suffix}"
