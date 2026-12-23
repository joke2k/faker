from .. import Provider as BaseProvider


class Provider(BaseProvider):
    """
    A Faker provider for the Luxembourgish VAT IDs
    """

    def vat_id(self) -> str:
        """
        http://ec.europa.eu/taxation_customs/vies/faq.html#item_11
        :return: a random Luxembourgish VAT ID with valid check digits
        """
        digits = self.numerify("%#####")
        return f"LU{digits}{int(digits) % 89:02d}"
