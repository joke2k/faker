from .. import Provider as PhoneNumberProvider


class Provider(PhoneNumberProvider):
    # Source: allocation tables of the Ministry of Internal Affairs and Communications
    # https://www.soumu.go.jp/main_sosiki/joho_tsusin/top/tel_number/number_shitei.html
    formats = (
        # Mobile: the digit after 070, 080 and 090 is never 0
        "070-%###-####",
        "080-%###-####",
        "090-%###-####",
        # Landline: Tokyo (03) and Osaka (06)
        "03-3###-####",
        "06-6###-####",
    )
