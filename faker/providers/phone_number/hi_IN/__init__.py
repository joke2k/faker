from ..en_IN import Provider as EnInPhoneNumberProvider


class Provider(EnInPhoneNumberProvider):
    """Implement phone number provider for ``hi_IN`` locale.

    Indian numbers are the same in every Indian locale, so this uses the
    ``en_IN`` formats: mobiles start with 6 to 9 and landlines are 0 followed
    by the STD code and subscriber number.
    """
