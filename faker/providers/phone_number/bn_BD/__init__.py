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

    formats = (
        "01 ### ######",
        "01###-######",
        "01#########",
        "+880 1### ######",
        "+880-1###-######",
        "+8801#########",
        "+880-2-#-####-####",
        "+880-###-###-###",
    )

    def phone_number(self) -> str:
        res = super(self.__class__, self).phone_number()
        return translate_to_bengali_digits(res)

    def msisdn(self) -> str:
        res = super(self.__class__, self).msisdn()
        return translate_to_bengali_digits(res)
