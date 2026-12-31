from .. import Provider as BaseProvider


class Provider(BaseProvider):
    """
    A Faker provider for the Slovakian VAT IDs
    """

    # The first digit is not 0 and the third one is 2, 3, 4, 7, 8 or 9.
    vat_id_formats = tuple(f"SK%#{third_digit}######" for third_digit in (2, 3, 4, 7, 8, 9))

    def vat_id(self) -> str:
        """
        http://ec.europa.eu/taxation_customs/vies/faq.html#item_11
        :return: a random Slovakian VAT ID, whose digits are divisible by 11
        """

        while True:
            vat_id = self.bothify(self.random_element(self.vat_id_formats))
            check_digit = -int(vat_id[2:]) * 10 % 11
            # No last digit makes these numbers divisible by 11.
            if check_digit != 10:
                return f"{vat_id}{check_digit}"

    def birth_number(self) -> str:
        """
        Birth Number (Czech/Slovak: rodné číslo (RČ))
        https://en.wikipedia.org/wiki/National_identification_number#Czech_Republic_and_Slovakia
        """
        birthdate = self.generator.date_of_birth()
        year = f"{birthdate:%y}"
        month = "%.2d" % (birthdate.month + self.random_element((0, 50)))
        day = f"{birthdate:%d}"
        if birthdate.year > 1953:
            sn = self.random_int(11, 9999)
        else:
            sn = self.random_int(11, 999)
        number = f"{year}{month}{day}{sn:0{4 if birthdate.year > 1953 else 3}d}"
        birth_number = str(int(number) // 11 * 11).zfill(len(number))
        return f"{birth_number[:6]}/{birth_number[6::]}"
