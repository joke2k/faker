from .. import Provider as PhoneNumberProvider


class Provider(PhoneNumberProvider):
    """Phone number provider for Turkey.

    Turkish numbers have ten digits after the country code +90 (or the
    trunk prefix 0): a three digit area or mobile operator code and a seven
    digit subscriber number, which never starts with 0 or 1.

    Source: https://en.wikipedia.org/wiki/Telephone_numbers_in_Turkey
    """

    cellphone_formats = (
        "+90 {{provider_code}} {{start_digit}}## ## ##",
        "+90{{provider_code}}{{start_digit}}######",
        "0{{provider_code}} {{start_digit}}## ## ##",
        "0 ({{provider_code}}) {{start_digit}}## ## ##",
        "0{{provider_code}}{{start_digit}}######",
    )

    landline_formats = (
        "+90 {{area_code}} {{start_digit}}## ## ##",
        "+90{{area_code}}{{start_digit}}######",
        "0{{area_code}} {{start_digit}}## ## ##",
        "0 ({{area_code}}) {{start_digit}}## ## ##",
        "0{{area_code}}{{start_digit}}######",
    )

    formats = cellphone_formats + landline_formats

    # Mobile operator codes: Türk Telekom, Turkcell and Vodafone
    provider_codes = (
        "501",
        "505",
        "506",
        "507",
        "530",
        "531",
        "532",
        "533",
        "534",
        "535",
        "536",
        "537",
        "538",
        "539",
        "541",
        "542",
        "543",
        "544",
        "545",
        "546",
        "547",
        "548",
        "549",
        "551",
        "552",
        "553",
        "554",
        "555",
        "559",
    )

    # Geographic area codes of the 81 provinces (İstanbul has two)
    area_codes = (
        "212",  # İstanbul (Avrupa)
        "216",  # İstanbul (Anadolu)
        "222",  # Eskişehir
        "224",  # Bursa
        "226",  # Yalova
        "228",  # Bilecik
        "232",  # İzmir
        "236",  # Manisa
        "242",  # Antalya
        "246",  # Isparta
        "248",  # Burdur
        "252",  # Muğla
        "256",  # Aydın
        "258",  # Denizli
        "262",  # Kocaeli
        "264",  # Sakarya
        "266",  # Balıkesir
        "272",  # Afyonkarahisar
        "274",  # Kütahya
        "276",  # Uşak
        "282",  # Tekirdağ
        "284",  # Edirne
        "286",  # Çanakkale
        "288",  # Kırklareli
        "312",  # Ankara
        "318",  # Kırıkkale
        "322",  # Adana
        "324",  # Mersin
        "326",  # Hatay
        "328",  # Osmaniye
        "332",  # Konya
        "338",  # Karaman
        "342",  # Gaziantep
        "344",  # Kahramanmaraş
        "346",  # Sivas
        "348",  # Kilis
        "352",  # Kayseri
        "354",  # Yozgat
        "356",  # Tokat
        "358",  # Amasya
        "362",  # Samsun
        "364",  # Çorum
        "366",  # Kastamonu
        "368",  # Sinop
        "370",  # Karabük
        "372",  # Zonguldak
        "374",  # Bolu
        "376",  # Çankırı
        "378",  # Bartın
        "380",  # Düzce
        "382",  # Aksaray
        "384",  # Nevşehir
        "386",  # Kırşehir
        "388",  # Niğde
        "412",  # Diyarbakır
        "414",  # Şanlıurfa
        "416",  # Adıyaman
        "422",  # Malatya
        "424",  # Elazığ
        "426",  # Bingöl
        "428",  # Tunceli
        "432",  # Van
        "434",  # Bitlis
        "436",  # Muş
        "438",  # Hakkari
        "442",  # Erzurum
        "446",  # Erzincan
        "452",  # Ordu
        "454",  # Giresun
        "456",  # Gümüşhane
        "458",  # Bayburt
        "462",  # Trabzon
        "464",  # Rize
        "466",  # Artvin
        "472",  # Ağrı
        "474",  # Kars
        "476",  # Iğdır
        "478",  # Ardahan
        "482",  # Mardin
        "484",  # Siirt
        "486",  # Şırnak
        "488",  # Batman
    )

    start_digits = ("2", "3", "4", "5", "6", "7", "8", "9")

    def start_digit(self) -> str:
        """
        :example: "4"
        """
        return self.random_element(self.start_digits)

    def provider_code(self) -> str:
        """
        :example: "532"
        """
        return self.random_element(self.provider_codes)

    def area_code(self) -> str:
        """
        :example: "212"
        """
        return self.random_element(self.area_codes)

    def cellphone_number(self) -> str:
        """
        :example: "0532 412 34 56"
        """
        pattern: str = self.random_element(self.cellphone_formats)
        return self.numerify(self.generator.parse(pattern))

    def landline_number(self) -> str:
        """
        :example: "0 (312) 412 34 56"
        """
        pattern: str = self.random_element(self.landline_formats)
        return self.numerify(self.generator.parse(pattern))

    def phone_number(self) -> str:
        pattern: str = self.random_element(self.formats)
        return self.numerify(self.generator.parse(pattern))
