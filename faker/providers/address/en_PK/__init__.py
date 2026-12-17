from .. import Provider as AddressProvider


class Provider(AddressProvider):
    """
    Address provider for the ``en_PK`` locale.

    Sources:
        - https://en.wikipedia.org/wiki/List_of_cities_in_Pakistan_by_population
        - https://en.wikipedia.org/wiki/Administrative_units_of_Pakistan
        - https://en.wikipedia.org/wiki/Postal_codes_in_Pakistan
    """

    city_formats = ("{{city_name}}",)

    street_name_formats = (
        "{{last_name}} {{street_suffix}}",
        "{{city_name}} {{street_suffix}}",
    )

    street_address_formats = (
        "{{building_number}} {{street_name}}",
        "House {{building_number}}, {{street_name}}",
    )

    address_formats = (
        "{{street_address}}, {{city}} {{postcode}}",
        "{{secondary_address}}, {{street_address}}, {{city}} {{postcode}}",
    )

    building_number_formats = ("%", "%#", "%##")

    secondary_address_formats = ("Flat %##", "Floor %", "Office %##")

    # Pakistani postal codes are five digits and never start with 0
    postcode_formats = ("%####",)

    street_suffixes = ("Avenue", "Bazaar", "Boulevard", "Lane", "Road", "Street")

    cities = (
        "Abbottabad",
        "Ahmedpur East",
        "Attock",
        "Bahawalnagar",
        "Bahawalpur",
        "Bannu",
        "Burewala",
        "Chakwal",
        "Chaman",
        "Chiniot",
        "Dadu",
        "Daska",
        "Dera Ghazi Khan",
        "Dera Ismail Khan",
        "Faisalabad",
        "Gilgit",
        "Gojra",
        "Gujranwala",
        "Gujrat",
        "Gwadar",
        "Hafizabad",
        "Hyderabad",
        "Islamabad",
        "Jacobabad",
        "Jhang",
        "Jhelum",
        "Kamoke",
        "Karachi",
        "Kasur",
        "Khairpur",
        "Khanewal",
        "Khuzdar",
        "Kohat",
        "Lahore",
        "Larkana",
        "Mandi Bahauddin",
        "Mardan",
        "Mingora",
        "Mirpur",
        "Mirpur Khas",
        "Multan",
        "Muridke",
        "Muzaffarabad",
        "Muzaffargarh",
        "Nawabshah",
        "Okara",
        "Pakpattan",
        "Peshawar",
        "Quetta",
        "Rahim Yar Khan",
        "Rawalpindi",
        "Sadiqabad",
        "Sahiwal",
        "Sargodha",
        "Sheikhupura",
        "Sialkot",
        "Skardu",
        "Sukkur",
        "Swabi",
        "Turbat",
        "Vehari",
        "Wah Cantonment",
    )

    # The four provinces, the federal capital and the two administered territories.
    # FATA merged into Khyber Pakhtunkhwa in 2018.
    states = (
        "Azad Jammu and Kashmir",
        "Balochistan",
        "Gilgit-Baltistan",
        "Islamabad Capital Territory",
        "Khyber Pakhtunkhwa",
        "Punjab",
        "Sindh",
    )

    # ISO 3166-2:PK subdivision codes, in the same order as ``states``
    states_abbr = ("JK", "BA", "GB", "IS", "KP", "PB", "SD")

    def city_name(self) -> str:
        """
        :example: 'Lahore'
        """
        return self.random_element(self.cities)

    def secondary_address(self) -> str:
        """
        :example: 'Flat 204'
        """
        return self.numerify(self.random_element(self.secondary_address_formats))

    def administrative_unit(self) -> str:
        """
        :example: 'Punjab'
        """
        return self.random_element(self.states)

    state = administrative_unit

    def state_abbr(self) -> str:
        """
        :example: 'PB'
        """
        return self.random_element(self.states_abbr)
