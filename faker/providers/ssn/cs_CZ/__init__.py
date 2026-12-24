from .. import Provider as BaseProvider


class Provider(BaseProvider):
    def vat_id(self) -> str:
        """
        http://ec.europa.eu/taxation_customs/vies/faq.html#item_11
        :return: A random Czech VAT ID

        Legal entities use their 8 digit identification number (IČO), whose
        last digit is a weighted mod 11 check digit. Natural persons use
        their birth number.
        """
        if self.random_int(0, 1):
            return "CZ" + self.birth_number().replace("/", "")
        ico = f"{self.random_int(0, 8_999_999):07d}"
        remainder = sum((8 - i) * int(digit) for i, digit in enumerate(ico)) % 11
        check_digit = (11 - remainder) % 10 if remainder > 1 else 1 - remainder
        return f"CZ{ico}{check_digit}"

    def birth_number(self) -> str:
        """
        Birth Number (Czech/Slovak: rodné číslo (RČ))
        https://en.wikipedia.org/wiki/National_identification_number#Czech_Republic_and_Slovakia
        """
        birthdate = self.generator.date_of_birth()
        year = f"{birthdate:%y}"
        month: str = "%.2d" % (birthdate.month + self.random_element((0, 50)))
        day = f"{birthdate:%d}"
        if birthdate.year > 1953:
            sn = self.random_int(11, 9999)
        else:
            sn = self.random_int(11, 999)
        number = f"{year}{month}{day}{sn:0{4 if birthdate.year > 1953 else 3}d}"
        birth_number = str(int(number) // 11 * 11).zfill(len(number))
        return f"{birth_number[:6]}/{birth_number[6:]}"
