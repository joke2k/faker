from faker.providers.person.bn_BD import translate_to_bengali_digits

from .. import Provider as PhoneNumberProvider


class Provider(PhoneNumberProvider):
    """
    Implement phone number provider for ``bn_BD`` locale.
    Sources:
        - https://en.wikipedia.org/wiki/Telephone_numbers_in_Bangladesh
    """

    country_calling_codes = tuple(
        translate_to_bengali_digits(code) for code in PhoneNumberProvider.country_calling_codes
    )

    # Third digit of a mobile number. 010 to 012 are spare or closed.
    mobile_operator_digits = ("3", "4", "5", "6", "7", "8", "9")

    formats = (
        # Mobile
        "01 {}## ######",
        "01{}##-######",
        "01{}########",
        "+880 1{}## ######",
        "+880-1{}##-######",
        "+8801{}########",
        # Landline, central and south-east zones
        "+880-2-2##-######",
        "+880-2-3##-######",
    )

    def phone_number(self) -> str:
        pattern = self.random_element(self.formats).format(self.random_element(self.mobile_operator_digits))
        return translate_to_bengali_digits(self.numerify(pattern))

    def msisdn(self) -> str:
        res = super(self.__class__, self).msisdn()
        return translate_to_bengali_digits(res)
