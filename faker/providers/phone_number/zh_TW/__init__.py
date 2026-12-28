from .. import Provider as PhoneNumberProvider

# Mobile numbers have ten digits and start with 090 to 098. The 099 range was
# used for personal numbers, not mobile phones, and closed in February 2026.
MOBILE_PREFIXES = ("090", "091", "092", "093", "094", "095", "096", "097", "098")

# Area code (with the trunk prefix 0) and subscriber number. The length of the
# subscriber number depends on the area code, and it never starts with 0 or 1.
LANDLINE_NUMBERS = (
    ("02", "2#######"),  # Taipei, New Taipei, Keelung
    ("03", "3######"),  # Taoyuan
    ("03", "5######"),  # Hsinchu
    ("03", "8######"),  # Hualien
    ("03", "9######"),  # Yilan
    ("037", "3#####"),  # Miaoli
    ("04", "2#######"),  # Taichung
    ("04", "7######"),  # Changhua
    ("049", "2######"),  # Nantou
    ("05", "2######"),  # Chiayi
    ("05", "5######"),  # Yunlin
    ("06", "2######"),  # Tainan
    ("06", "9######"),  # Penghu
    ("07", "3######"),  # Kaohsiung
    ("08", "7######"),  # Pingtung
    ("082", "3#####"),  # Kinmen
    ("0836", "2####"),  # Matsu
    ("089", "3#####"),  # Taitung
)


class Provider(PhoneNumberProvider):
    """Implement phone number provider for ``zh_TW`` locale.

    Sources:

    - https://en.wikipedia.org/wiki/Telephone_numbers_in_Taiwan
    - Exchange codes assigned by the National Communications Commission (2018):
      https://web.archive.org/web/20181229123428/https://www.ncc.gov.tw/chinese/files/14040/%E5%B8%82%E5%85%A7%E4%BA%A4%E6%8F%9B%E6%A9%9F%E5%B1%80%E7%A2%BC%E6%A0%B8%E9%85%8D%E7%8F%BE%E6%B3%81.pdf
    """

    formats = (
        *(f"{prefix}#######" for prefix in MOBILE_PREFIXES),
        *(f"{prefix}#-######" for prefix in MOBILE_PREFIXES),
        *(f"({area_code}) {number}" for area_code, number in LANDLINE_NUMBERS),
        *(f"{area_code}-{number}" for area_code, number in LANDLINE_NUMBERS),
        *(f"{area_code} {number}" for area_code, number in LANDLINE_NUMBERS),
    )
