from collections import OrderedDict

from .. import Provider as AddressProvider


class Provider(AddressProvider):
    """Implement address provider for ``si_LK`` locale (Sinhala, Sri Lanka)."""

    building_number_formats = ("%", "%#", "%##", "%#/%", "%##/%")

    street_suffixes = ("පටුමග", "පාර", "මාවත", "වීදිය")

    street_name_formats = ("{{last_name}} {{street_suffix}}",)

    street_address_formats = ("අංක {{building_number}}, {{street_name}}",)

    # Sri Lanka Post asks for the postcode after the name of the postal town.
    # Source: https://slpost.gov.lk/services/sending-and-receiving-mail/
    address_formats = ("{{street_address}}\n{{city_with_postcode}}",)

    # Municipal and urban councils, each with the postcode of its main post office. Councils whose postcode is missing
    # from the second source are left out.
    # Sources (last checked 2026-12-24):
    #   names: Department of Census and Statistics, https://www.statistics.gov.lk/abstract2024/CHAP2/2.4.pdf
    #   postcodes: https://github.com/slwdc/Postal-Codes
    city_postcodes = OrderedDict(
        (
            ("අක්කරපත්තුව", "32400"),
            ("අනුරාධපුරය", "50000"),
            ("අම්පාර", "32000"),
            ("අම්බලන්ගොඩ", "80300"),
            ("ඇඹිලිපිටිය", "70200"),
            ("එරාවුර්", "30300"),
            ("කඩුගන්නාව", "20300"),
            ("කඩුවෙල", "10640"),
            ("කල්මුණේ", "32300"),
            ("කළුතර", "12000"),
            ("කෑගල්ල", "71000"),
            ("කින්නියා", "31100"),
            ("කුරුණෑගල", "60000"),
            ("කුලියාපිටිය", "60200"),
            ("කොලොන්නාව", "10600"),
            ("කොළඹ", "00100"),
            ("ගම්පහ", "11000"),
            ("ගම්පොල", "20500"),
            ("ගාල්ල", "80000"),
            ("ජා ඇල", "11350"),
            ("ත්‍රිකුණාමලය", "31000"),
            ("දඹුල්ල", "21100"),
            ("නාවලපිටිය", "20650"),
            ("නුවර එළිය", "22200"),
            ("පානදුර", "12500"),
            ("පෑලියගොඩ", "11830"),
            ("පුත්තලම", "61300"),
            ("බණ්ඩාරවෙල", "90100"),
            ("බදුල්ල", "90000"),
            ("බලංගොඩ", "70100"),
            ("බේරුවල", "12070"),
            ("බොරලැස්ගමුව", "10290"),
            ("මඩකලපුව", "30000"),
            ("මන්නාරම", "41000"),
            ("මහනුවර", "20000"),
            ("මහරගම", "10280"),
            ("මාතර", "81000"),
            ("මාතලේ", "21000"),
            ("මිනුවන්ගොඩ", "11550"),
            ("මීගමුව", "11500"),
            ("මොරටුව", "10400"),
            ("යාපනය", "40000"),
            ("රත්නපුරය", "70000"),
            ("වත්තේගම", "20810"),
            ("වවුනියාව", "43000"),
            ("වැලිගම", "81700"),
            ("හපුතලේ", "90160"),
            ("හම්බන්තොට", "82000"),
            ("හලාවත", "61000"),
            ("හික්කඩුව", "80240"),
            ("හොරණ", "12400"),
        )
    )

    # Source: Department of Census and Statistics, https://www.statistics.gov.lk/abstract2024/CHAP2/2.6.pdf
    districts = (
        "අනුරාධපුරය",
        "අම්පාර",
        "කළුතර",
        "කෑගල්ල",
        "කිලිනොච්චි",
        "කුරුණෑගල",
        "කොළඹ",
        "ගම්පහ",
        "ගාල්ල",
        "ත්‍රිකුණාමලය",
        "නුවර එළිය",
        "පුත්තලම",
        "පොළොන්නරුව",
        "බදුල්ල",
        "මඩකලපුව",
        "මන්නාරම",
        "මහනුවර",
        "මාතර",
        "මාතලේ",
        "මුලතිව්",
        "මොණරාගල",
        "යාපනය",
        "රත්නපුරය",
        "වවුනියාව",
        "හම්බන්තොට",
    )

    # Source: https://github.com/unicode-org/cldr/blob/main/common/subdivisions/si.xml (ISO 3166-2:LK)
    provinces = (
        "උතුර",
        "උතුරු මැද",
        "ඌව",
        "දකුණ",
        "නැගෙනහිර",
        "බස්නාහිර",
        "මධ්‍යම",
        "වයඹ",
        "සබරගමුව",
    )

    def city(self) -> str:
        """
        :example: 'මහනුවර'
        """
        return self.random_element(tuple(self.city_postcodes))

    def postcode(self) -> str:
        """
        :example: '20000'
        """
        return self.random_element(tuple(self.city_postcodes.values()))

    def city_with_postcode(self) -> str:
        """Return a city together with its own postcode.

        :example: 'මහනුවර 20000'
        """
        city = self.city()
        return f"{city} {self.city_postcodes[city]}"

    def district(self) -> str:
        """
        :example: 'නුවර එළිය'
        """
        return self.random_element(self.districts)

    def province(self) -> str:
        """
        :example: 'වයඹ'
        """
        return self.random_element(self.provinces)

    administrative_unit = province
