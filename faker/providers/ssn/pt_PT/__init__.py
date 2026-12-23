from .. import Provider as BaseProvider


class Provider(BaseProvider):
    """
    A Faker provider for the Portuguese VAT IDs
    """

    def vat_id(self) -> str:
        """
        http://ec.europa.eu/taxation_customs/vies/faq.html#item_11
        :return: A random Portuguese VAT ID with a valid check digit
        """
        digits = self.numerify("%#######")
        total = sum(weight * int(digit) for weight, digit in zip(range(9, 1, -1), digits))
        return f"PT{digits}{-total % 11 % 10}"
