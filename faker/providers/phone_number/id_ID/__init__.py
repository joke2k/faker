from .. import Provider as PhoneNumberProvider


class Provider(PhoneNumberProvider):
    # Currently this is my own work
    # The trunk prefix 0 is dropped after the +62 country code, so the digit
    # that follows +62 is never 0 (e.g. 021 becomes +62 21, 0812 becomes +62 812).
    landline_formats = (
        "+62-{area}-%##-####",
        "+62 ({area}) %## ####",
        "+62 ({area}) %##-####",
        "(0{area}) %## ####",
        "(0{area}) %##-####",
    )

    # Area codes of major cities, without the trunk prefix 0.
    # Source: https://github.com/google/libphonenumber/blob/master/resources/geocoding/en/62.txt
    area_codes = (
        "21",  # Jakarta
        "22",  # Bandung
        "24",  # Semarang
        "31",  # Surabaya
        "61",  # Medan
        "251",  # Bogor
        "274",  # Yogyakarta
        "341",  # Malang
        "361",  # Denpasar
        "411",  # Makassar
        "511",  # Banjarmasin
        "541",  # Samarinda
        "561",  # Pontianak
        "711",  # Palembang
        "751",  # Padang
        "761",  # Pekanbaru
    )

    # Mobile prefixes, without the trunk prefix 0, grouped by the brand that issued them.
    # Source: https://github.com/google/libphonenumber/blob/master/resources/carrier/en/62.txt
    mobile_prefixes = (
        # Telkomsel
        "811",
        "812",
        "813",
        "821",
        "822",
        "823",
        "851",
        "852",
        "853",
        # Indosat Ooredoo Hutchison (IM3 and Tri)
        "814",
        "815",
        "816",
        "855",
        "856",
        "857",
        "858",
        "895",
        "896",
        "897",
        "898",
        "899",
        # XL
        "817",
        "818",
        "819",
        "859",
        "877",
        "878",
        "879",
        # Axis
        "831",
        "832",
        "833",
        "838",
        # Smartfren
        "881",
        "882",
        "883",
        "887",
        "888",
        "889",
    )

    cellphone_formats = (
        "0{prefix}-####-####",
        "0{prefix}-###-####",
        "0{prefix}########",
        "+62 {prefix}-####-####",
        "+62{prefix}########",
        "0{prefix} #### ####",
        "+62 {prefix} #### ####",
    )

    def cellphone_number(self) -> str:
        """
        Returns an Indonesian mobile number that starts with a real operator prefix.

        :sample:
        """
        prefix = self.random_element(self.mobile_prefixes)
        return self.numerify(self.random_element(self.cellphone_formats).format(prefix=prefix))

    def landline_number(self) -> str:
        """
        Returns an Indonesian landline number that starts with a real area code.

        :sample:
        """
        area = self.random_element(self.area_codes)
        return self.numerify(self.random_element(self.landline_formats).format(area=area))

    def phone_number(self) -> str:
        if self.generator.random.random() < 0.5:
            return self.cellphone_number()
        return self.landline_number()
