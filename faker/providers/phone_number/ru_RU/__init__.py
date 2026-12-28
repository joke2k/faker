from .. import Provider as PhoneNumberProvider


class Provider(PhoneNumberProvider):
    formats = (
        "+7 ### ### ####",
        "+7 ### ### ## ##",
        "+7 (###) ###-##-##",
        "+7 (###) ###-####",
        "+7##########",
        "8 ### ### ####",
        "8 ### ### ## ##",
        "8 (###) ###-##-##",
        "8 (###) ###-####",
        "8##########",
    )

    def phone_number(self) -> str:
        # Russia and Kazakhstan share the +7 calling code. The blocks
        # 000-099, 600-699 and 700-799 are allocated exclusively to
        # Kazakhstan, so the first national digit must not be 0, 6 or 7.
        phone_format = self.random_element(self.formats)
        first_digit = self.random_element("1234589")
        return self.numerify(phone_format.replace("#", first_digit, 1))
