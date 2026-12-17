from .. import Provider as PhoneNumberProvider


class Provider(PhoneNumberProvider):
    """
    Phone number provider for the ``en_PK`` locale.

    Mobile numbers are 030X to 034X followed by seven digits; landlines carry an area code.

    Sources:
        - https://en.wikipedia.org/wiki/Telephone_numbers_in_Pakistan
    """

    formats = (
        # mobile: 030X to 034X, then seven digits
        "030#-#######",
        "031#-#######",
        "032#-#######",
        "033#-#######",
        "034#-#######",
        "030########",
        "031########",
        "032########",
        "033########",
        "034########",
        "+9230########",
        "+9231########",
        "+9232########",
        "+9233########",
        "+9234########",
        # landline: Karachi, Lahore, Islamabad/Rawalpindi, Faisalabad, Peshawar, Multan
        "021-3#######",
        "042-3#######",
        "051-%######",
        "041-%######",
        "091-%######",
        "061-%######",
    )
