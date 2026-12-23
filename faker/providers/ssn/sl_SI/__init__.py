from .. import Provider as BaseProvider


class Provider(BaseProvider):
    """
    A Faker provider for the Slovenian VAT IDs
    """

    def vat_id(self) -> str:
        """
        http://ec.europa.eu/taxation_customs/vies/faq.html#item_11
        :return: a random Slovenian VAT ID with a valid check digit
        """
        while True:
            digits = self.numerify("%######")
            total = sum(weight * int(digit) for weight, digit in zip(range(8, 1, -1), digits))
            # numbers with a remainder of 0 are not issued
            if total % 11:
                return f"SI{digits}{-total % 11 % 10}"
