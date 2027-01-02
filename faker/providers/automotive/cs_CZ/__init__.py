import string

from .. import Provider as AutomotiveProvider


class Provider(AutomotiveProvider):
    """Implement automotive provider for ``cs_CZ`` locale.

    Sources:

    - https://en.wikipedia.org/wiki/Vehicle_registration_plates_of_the_Czech_Republic
    """

    # Second character of the plate, one letter per region
    license_plate_region_codes = (
        "A",  # Praha
        "B",  # Jihomoravský kraj
        "C",  # Jihočeský kraj
        "E",  # Pardubický kraj
        "H",  # Královéhradecký kraj
        "J",  # Kraj Vysočina
        "K",  # Karlovarský kraj
        "L",  # Liberecký kraj
        "M",  # Olomoucký kraj
        "P",  # Plzeňský kraj
        "S",  # Středočeský kraj
        "T",  # Moravskoslezský kraj
        "U",  # Ústecký kraj
        "Z",  # Zlínský kraj
    )

    # "1A2 3456", and "1AB 2345" once a region used up the numeric series
    license_plate_formats = (
        "%{{region}}# ####",
        "%{{region}}? ####",
    )

    # Letters that look like digits or are not used on Czech plates are left out
    license_plate_letters = "".join(c for c in string.ascii_uppercase if c not in "GOQW")

    def license_plate(self) -> str:
        """Generate a license plate."""
        pattern: str = self.random_element(self.license_plate_formats)
        pattern = pattern.replace("{{region}}", self.random_element(self.license_plate_region_codes))
        return self.bothify(pattern, letters=self.license_plate_letters)
