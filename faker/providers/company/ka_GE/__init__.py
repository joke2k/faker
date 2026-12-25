from .. import Provider as CompanyProvider


class Provider(CompanyProvider):

    # uses surnames from the existing file (ka_GE) person provider
    formats = (
        "{{company_suffix}} {{last_name}}",
        "{{company_suffix}} {{last_name}} და პარტნიორები",
    )

    company_suffixes = (
        # Georgian Law on Entpreneurs, Article 16(3):
        # https://matsne.gov.ge/ka/document/view/5230186
        "შპს",
        "სს",
    )

    catch_phrase_words = (
        # Georgian adaptations of general business vocabulary
        (
            "მოწინავე",
            "ახლებური",
            "სანდო",
            "ავტომატიზებული",
            "თანამედროვე",
            "დახვეწილი",
            "გაერთიანებული",
            "უსაფრთხო",
        ),
        (
            "ციფრული",
            "გლობალური",
            "ინტერაქტიული",
            "დინამიკური",
            "სტრატეგიული",
            "ჭკვიანი",
            "ეფექტიანი",
            "მოქნილი",
        ),
        (
            "სისტემა",
            "პლატფორმა",
            "ტექნოლოგია",
            "გამოსავალი",
            "ინფრასტრუქტურა",
            "მომსახურება",
            "ქსელი",
            "პროდუქტი",
        ),
    )
    bsWords = (
        # Georgian adaptations of general business vocabulary
        (
            "განავითარეთ",
            "შექმენით",
            "დახვეწეთ",
            "გააერთიანეთ",
            "გააფართოეთ",
            "დანერგეთ",
            "მართეთ",
            "გაამარტივეთ",
        ),
        (
            "ინოვაციური",
            "ციფრული",
            "გლობალური",
            "თანამედროვე",
            "მოქნილი",
            "ეფექტიანი",
            "უსაფრთხო",
            "დინამიკური",
        ),
        (
            "სისტემები",
            "ტექნოლოგიები",
            "პლატფორმები",
            "ქსელები",
            "მომსახურებები",
            "პროდუქტები",
            "პროექტები",
            "რესურსები",
        ),
    )
