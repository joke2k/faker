from .. import Provider as PhoneNumberProvider


class Provider(PhoneNumberProvider):
    # Source: Oman National Numbering Plan, TRA communication to the ITU of 14 September 2025
    # https://www.itu.int/dms_pub/itu-t/oth/02/02/T020200009F0009PDFE.pdf
    # Omani numbers have 8 digits and no trunk prefix.

    cellphone_formats = (
        "{{mobile_prefix}}#####",
        "{{mobile_prefix}}# ####",
        "+968{{mobile_prefix}}#####",
        "+968 {{mobile_prefix}}# ####",
    )

    telephone_formats = (
        "{{landline_prefix}}######",
        "{{landline_prefix}}## ####",
        "+968{{landline_prefix}}######",
        "+968 {{landline_prefix}}## ####",
    )

    formats = cellphone_formats + telephone_formats

    def mobile_prefix(self) -> str:
        # First three digits. Only 901 to 909 are assigned in the 90 range, hence "90%".
        return self.random_element(
            [
                "71#",
                "72#",
                "74#",
                "75#",
                "76#",
                "77#",
                "78#",
                "79#",
                "90%",
                "91#",
                "92#",
                "93#",
                "94#",
                "95#",
                "96#",
                "97#",
                "98#",
                "99#",
            ]
        )

    def landline_prefix(self) -> str:
        return self.random_element(
            [
                "22",  # nationwide
                "23",  # Dhofar and Al Wusta
                "24",  # Muscat
                "25",  # Ad Dakhiliyah, Ash Sharqiyah and Adh Dhahirah
                "26",  # Al Batinah and Musandam
            ]
        )

    def cellphone_number(self) -> str:
        pattern: str = self.random_element(self.cellphone_formats)
        return self.numerify(self.generator.parse(pattern))

    def telephone_number(self) -> str:
        pattern: str = self.random_element(self.telephone_formats)
        return self.numerify(self.generator.parse(pattern))

    def phone_number(self) -> str:
        pattern: str = self.random_element(self.formats)
        return self.numerify(self.generator.parse(pattern))
