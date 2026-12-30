from .. import Provider as PhoneNumberProvider


class Provider(PhoneNumberProvider):
    """Implement phone number provider for ``el_GR`` locale.

    Greek numbers have ten digits. Mobile numbers start with 69 and landline
    numbers start with 2, followed by the rest of the area code.
    Source: https://www.itu.int/dms_pub/itu-t/oth/02/02/T02020000550002PDFE.pdf
    """

    mobile_codes = ("690", "691", "693", "694", "695", "697", "698", "699")

    # Athens (21) has its own formats, because its area code is shorter.
    area_codes = (
        "2221",  # Chalkida
        "2231",  # Lamia
        "2237",  # Karpenisi
        "2241",  # Rhodes
        "2251",  # Mytilene
        "2261",  # Livadeia
        "2265",  # Amfissa
        "2271",  # Chios
        "2273",  # Samos
        "2281",  # Syros
        "2310",  # Thessaloniki
        "2321",  # Serres
        "2331",  # Veria
        "2341",  # Kilkis
        "2351",  # Katerini
        "2371",  # Polygyros
        "2381",  # Edessa
        "2385",  # Florina
        "2410",  # Larissa
        "2421",  # Volos
        "2431",  # Trikala
        "2441",  # Karditsa
        "2461",  # Kozani
        "2462",  # Grevena
        "2467",  # Kastoria
        "2510",  # Kavala
        "2521",  # Drama
        "2531",  # Komotini
        "2541",  # Xanthi
        "2551",  # Alexandroupoli
        "2610",  # Patras
        "2621",  # Pyrgos
        "2631",  # Missolonghi
        "2645",  # Lefkada
        "2651",  # Ioannina
        "2661",  # Corfu
        "2665",  # Igoumenitsa
        "2671",  # Argostoli
        "2681",  # Arta
        "2682",  # Preveza
        "2695",  # Zakynthos
        "2710",  # Tripoli
        "2721",  # Kalamata
        "2731",  # Sparta
        "2741",  # Corinth
        "2752",  # Nafplio
        "2810",  # Heraklion
        "2821",  # Chania
        "2831",  # Rethymno
        "2841",  # Agios Nikolaos
    )

    formats = (
        # Mobile
        "{mobile_code}#######",
        "{mobile_code}# ######",
        "{mobile_code}# ### ###",
        "(+30) {mobile_code}# ######",
        "+30 {mobile_code}# ######",
        "+30{mobile_code}#######",
        # Landline, Athens
        "210#######",
        "210 #######",
        "210 ### ####",
        # Landline, other areas
        "{area_code}######",
        "{area_code} ######",
        "{area_code} ### ###",
        "(+30) {area_code} ######",
        "+30 {area_code} ######",
        "+30{area_code}######",
    )

    def phone_number(self) -> str:
        number_format: str = self.random_element(self.formats)
        number_format = number_format.replace("{mobile_code}", self.random_element(self.mobile_codes))
        number_format = number_format.replace("{area_code}", self.random_element(self.area_codes))
        return self.numerify(number_format)
