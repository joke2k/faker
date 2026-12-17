import pytest

from faker.providers.address.en_NZ import Provider as EnNzAddressProvider
from faker.providers.address.zh_TW import Provider as ZhTwAddressProvider
from faker.providers.company.nl_NL import Provider as NlNlCompanyProvider
from faker.providers.job.ja_JP import Provider as JaJpJobProvider
from faker.providers.person.bn_BD import Provider as BnBdPersonProvider
from faker.providers.person.fa_IR import Provider as FaIrPersonProvider


@pytest.mark.parametrize(
    "values, expected, glued",
    [
        (EnNzAddressProvider.te_reo_parts, ("pa", "papa"), "papapa"),
        (ZhTwAddressProvider.street_names, ("國凱", "八德"), "國凱八德"),
        (
            NlNlCompanyProvider.large_companies,
            ("Kruidvat", "Van Merksteijn Steel"),
            "KruidvatVan Merksteijn Steel",
        ),
        (
            NlNlCompanyProvider.large_companies,
            ("Karwei", "Varo Energy"),
            "KarweiVaro Energy",
        ),
        (JaJpJobProvider.jobs, ("エンジニア", "演奏家"), "エンジニア演奏家"),
        (
            BnBdPersonProvider.language_names,
            ("বিহারী ভাষা", "বিসলামা"),
            "বিহারী ভাষাবিসলামা",
        ),
        (FaIrPersonProvider.first_names_female, ("فاطميا", "سارينا"), "فاطمياسارينا"),
    ],
)
def test_list_entries_are_not_concatenated(values, expected, glued):
    for value in expected:
        assert value in values
    assert glued not in values
