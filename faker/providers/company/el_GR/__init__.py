from .. import Provider as CompanyProvider


class Provider(CompanyProvider):
    """Implement company provider for ``el_GR`` locale.

    The legal forms Α.Ε., Ε.Ε., Ε.Π.Ε., Ι.Κ.Ε. and Ο.Ε. follow the company types
    of the Greek National Registry of Administrative Procedures.
    Source: https://mitos.gov.gr/
    Last verified: December 2026
    """

    formats = (
        "{{last_name}} {{company_suffix}}",
        "{{last_name}}-{{last_name}}",
        "{{last_name}}-{{last_name}} {{company_suffix}}",
        "{{last_name}}, {{last_name}} και {{last_name}}",
    )
    company_suffixes = (
        "Α.Β.Ε.Ε.",
        "Α.Ε.",
        "Α.Ε. ΟΜΙΛΟΣ ΕΤΑΙΡΕΙΩΝ",
        "Ε.Ε.",
        "Ε.Π.Ε.",
        "Ι.Κ.Ε.",
        "Ο.Ε.",
        "και υιοί",
    )
