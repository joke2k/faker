from typing import Optional

from ....typing import SexLiteral
from .. import Provider as SsnProvider


class Provider(SsnProvider):
    """
    Implement SSN provider for ``ar_EG`` locale.

    ``ssn()`` returns an Egyptian national ID number, the
    14-digit number printed on the Egyptian national identity card. It is
    laid out as ``CYYMMDDGGSSSSK``:

    - ``C``: century of birth (``2`` for the 1900s, ``3`` for the 2000s)
    - ``YYMMDD``: date of birth
    - ``GG``: governorate code of the place of birth registration
    - ``SSSS``: birth registration sequence; the last digit (digit 13 of
      the number) is odd for males and even for females
    - ``K``: check digit. Its algorithm is not officially published, so a
      random digit is generated.

    Sources:
    - https://en.wikipedia.org/wiki/Egyptian_National_Identity_Card
    """

    # Governorate codes used in the national ID number, plus ``88`` for
    # people born outside Egypt.
    governorate_codes = (
        "01",  # Cairo
        "02",  # Alexandria
        "03",  # Port Said
        "04",  # Suez
        "11",  # Damietta
        "12",  # Dakahlia
        "13",  # Sharqia
        "14",  # Qalyubia
        "15",  # Kafr El Sheikh
        "16",  # Gharbia
        "17",  # Monufia
        "18",  # Beheira
        "19",  # Ismailia
        "21",  # Giza
        "22",  # Beni Suef
        "23",  # Faiyum
        "24",  # Minya
        "25",  # Asyut
        "26",  # Sohag
        "27",  # Qena
        "28",  # Aswan
        "29",  # Luxor
        "31",  # Red Sea
        "32",  # New Valley
        "33",  # Matrouh
        "34",  # North Sinai
        "35",  # South Sinai
        "88",  # Born outside Egypt
    )

    def ssn(self, min_age: int = 0, max_age: int = 100, gender: Optional[SexLiteral] = None) -> str:
        """
        Returns a 14-digit Egyptian national ID number.

        :param min_age: minimum age of the person, in years
        :param max_age: maximum age of the person, in years
        :param gender: ``"M"`` or ``"F"``; a random one is chosen if omitted

        :sample:
        :sample: min_age=18, max_age=60, gender='F'
        """
        if gender is None:
            gender = self.random_element(("M", "F"))
        elif gender not in ("M", "F"):
            raise ValueError('Gender must be "M", "F" or None')

        birthday = self.generator.date_of_birth(minimum_age=min_age, maximum_age=max_age)
        century = birthday.year // 100 - 17
        governorate = self.random_element(self.governorate_codes)

        # The sequence is never 0000, and its last digit encodes the gender.
        if gender == "M":
            sequence = self.random_int(min=0, max=4999) * 2 + 1
        else:
            sequence = self.random_int(min=1, max=4999) * 2

        check_digit = self.random_int(min=0, max=9)

        return f"{century}{birthday:%y%m%d}{governorate}{sequence:04d}{check_digit}"
