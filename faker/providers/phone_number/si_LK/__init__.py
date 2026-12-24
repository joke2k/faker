from .. import Provider as PhoneNumberProvider


class Provider(PhoneNumberProvider):
    """Implement phone number provider for ``si_LK`` locale (Sinhala, Sri Lanka).

    A national number has nine digits after the trunk prefix 0. A mobile number is an operator code (7x) and seven
    digits. A landline number is an area code, an operator digit and six digits.
    Source: https://en.wikipedia.org/wiki/Telephone_numbers_in_Sri_Lanka (last checked 2026-12-24)
    """

    # 74 is left out because only a part of it (740 to 744) is in use.
    mobile_codes = ("70", "71", "72", "75", "76", "77", "78")

    area_codes = (
        "11",
        "21",
        "23",
        "24",
        "25",
        "26",
        "27",
        "31",
        "32",
        "33",
        "34",
        "35",
        "36",
        "37",
        "38",
        "41",
        "45",
        "47",
        "51",
        "52",
        "54",
        "55",
        "57",
        "63",
        "65",
        "66",
        "67",
        "81",
        "91",
    )

    landline_operator_digits = ("2", "3", "4", "7")

    formats = (
        # Mobile
        "0{{mobile_code}} ### ####",
        "0{{mobile_code}}#######",
        "+94 {{mobile_code}} ### ####",
        "+94{{mobile_code}}#######",
        # Landline
        "0{{area_code}} {{landline_operator_digit}}## ####",
        "+94 {{area_code}} {{landline_operator_digit}}## ####",
    )

    def mobile_code(self) -> str:
        """
        :example: '77'
        """
        return self.random_element(self.mobile_codes)

    def area_code(self) -> str:
        """
        :example: '52'
        """
        return self.random_element(self.area_codes)

    def landline_operator_digit(self) -> str:
        """
        :example: '2'
        """
        return self.random_element(self.landline_operator_digits)

    def phone_number(self) -> str:
        """
        :example: '077 123 4567'
        """
        pattern: str = self.random_element(self.formats)
        return self.numerify(self.generator.parse(pattern))
