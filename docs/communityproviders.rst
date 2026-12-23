.. ref-communityproviders:

Community Providers
===================

Here's a list of Providers written by the community:

+---------------+---------------------------+----------------------------------+
| Provider name | Description               | URL                              |
+===============+===========================+==================================+
| AI Provider   | Fake data for AI/ML       | `faker-ai-provider`_             |
|               | models, companies, and    |                                  |
|               | datasets.                 |                                  |
+---------------+---------------------------+----------------------------------+
| Airtravel     | Airport names, airport    | `faker_airtravel`_               |
|               | codes, and flights.       |                                  |
+---------------+---------------------------+----------------------------------+
| Biology       | Fake data from biology    | `faker_biology`_                 |
|               | and life-science domains  |                                  |
|               | for testing purposes      |                                  |
+---------------+---------------------------+----------------------------------+
| Credit Score  | Fake credit score data    | `faker_credit_score`_            |
|               | for testing purposes      |                                  |
+---------------+---------------------------+----------------------------------+
| CTI           | Cyber threat intelligence | `faker-cti`_                     |
|               | data: STIX 2.1 objects,   |                                  |
|               | MITRE ATT&CK, TLP, CVE.   |                                  |
+---------------+---------------------------+----------------------------------+
| Datasets      | Build providers based     | `faker-datasets`_                |
|               | on datasets               |                                  |
+---------------+---------------------------+----------------------------------+
| Ecommerce     | Fake data for e-commerce  | `faker-ecommerce-provider`_      |
|               | e.g. products, orders     |                                  |
+---------------+---------------------------+----------------------------------+
| Education     | Public school name and    | `faker_education`_               |
|               | info for testing purposes |                                  |
+---------------+---------------------------+----------------------------------+
| Faker File    | Generate files with fake  | `faker-file`_                    |
|               | content                   |                                  |
+---------------+---------------------------+----------------------------------+
| Geoscience    | Earth sciences-related    | `faker_geoscience`_              |
|               | fake-random data          |                                  |
|               | generators.               |                                  |
+---------------+---------------------------+----------------------------------+
| Healthcare    | Multi-language medical    | `faker_healthcare`_              |
|               | data: diseases, ICD-10,   |                                  |
|               | medications, and more.    |                                  |
+---------------+---------------------------+----------------------------------+
| Market Data   | Fake market data          |                                  |
|               | identifiers (SEDOL, CUSIP,| `faker_marketdata`_              |
|               | ISIN, etc.)               |                                  |
|               |                           |                                  |
+---------------+---------------------------+----------------------------------+
| Microservice  | Fake microservice names   | `faker_microservice`_            |
+---------------+---------------------------+----------------------------------+
| Music         | Music genres, subgenres,  | `faker_music`_                   |
|               | and instruments.          |                                  |
+---------------+---------------------------+----------------------------------+
| Observability | Fake logs, correlated     | `faker-observability-provider`_  |
|               | OpenTelemetry-style       |                                  |
|               | traces, and k8s metadata. |                                  |
+---------------+---------------------------+----------------------------------+
| Posts         | Fake posts in markdown    | `mdgen`_                         |
|               | format                    |                                  |
+---------------+---------------------------+----------------------------------+
| PySpark       | Fake PySpark DataFrame    | `faker_pyspark`_                 |
|               | and Schema generator      |                                  |
+---------------+---------------------------+----------------------------------+
| Vehicle       | Fake vehicle information  | `faker_vehicle`_                 |
|               | includes Year Make Model  |                                  |
+---------------+---------------------------+----------------------------------+
| WebProvider   | Web-related data such as  | `faker_web`_                     |
|               | mime-type and web server  |                                  |
|               | versions.                 |                                  |
+---------------+---------------------------+----------------------------------+
| Wi-Fi ESSID   | Fake Wi-Fi ESSIDs.        | `faker_wifi_essid`_              |
+---------------+---------------------------+----------------------------------+
| Optional      | Small wrapper around      | `optional_faker`_                |
|               | faker, to make values     |                                  |
|               | optional!                 |                                  |
+---------------+---------------------------+----------------------------------+
| Presidio      | Create synthetic datasets | `presidio-evaluator`_            |
| Sentence      | for training Named Entity |                                  |
| Faker         | Recognition models        |                                  |
|               | using Faker.              |                                  |
+---------------+---------------------------+----------------------------------+
| Security      | Fake data related to      | `faker-security`_                |
|               | security e.g. CVSS, CVE   |                                  |
+---------------+---------------------------+----------------------------------+
| Scientific    | Fake author identifiers   | `faker_researcher_ids`_          |
|               | for scientific databases  |                                  |
|               | (Scopus, ORCID etc.)      |                                  |
+---------------+---------------------------+----------------------------------+
| Sci Fi        | Fake science fiction      | `faker-galactic`_                |
|               | themed data from popular  |                                  |
|               | sci-fi universes          |                                  |
+---------------+---------------------------+----------------------------------+
| Japanese      | Real Japanese postal      | `faker-ja-extended`_             |
|               | addresses, 140k+ surnames |                                  |
|               | with readings, and tricky |                                  |
|               | surname catalog.          |                                  |
+---------------+---------------------------+----------------------------------+
| Vedic         | Fake data for Vedic       | `faker-vedic-astrology`_         |
| Astrology     | (sidereal) astrology      |                                  |
|               | birth charts: planets,    |                                  |
|               | houses, signs,            |                                  |
|               | nakshatras, retrograde    |                                  |
+---------------+---------------------------+----------------------------------+
| Paymos        | Fake `Paymos`_ crypto     | `faker-paymos`_                  |
|               | payment invoices, signed  |                                  |
|               | webhooks, and RFC 9457    |                                  |
|               | error fixtures.           |                                  |
+---------------+---------------------------+----------------------------------+

If you want to add your own provider to this list, please submit a Pull Request to our `repo`_.

In order to be included, your provider must satisfy these requirements:

* it must have tests.
* it must be published on PyPI.
* it must have an `OSI-Approved`_ License.
* it must not duplicate any functionality already present in ``Faker``.
* it must not contain any profanity, either in code or in documentation.
* it must not contain any malicious nor any kind of telemetry code.

.. _repo: https://github.com/joke2k/faker/
.. _faker_pk: https://pypi.org/project/faker-pk/
.. _OSI-Approved: https://opensource.org/licenses/alphabetical
.. _faker-ai-provider: https://pypi.org/project/faker-ai-provider/
.. _faker_airtravel: https://pypi.org/project/faker_airtravel/
.. _faker_biology: https://pypi.org/project/faker_biology/
.. _faker_credit_score: https://pypi.org/project/faker-credit-score/
.. _faker-cti: https://pypi.org/project/faker-cti/
.. _faker-datasets: https://pypi.org/project/faker-datasets/
.. _faker_education: https://pypi.org/project/faker_education/
.. _faker-ecommerce-provider: https://pypi.org/project/faker-ecommerce-provider/
.. _faker-file: https://pypi.org/project/faker-file/
.. _faker_geoscience: https://pypi.org/project/faker-geoscience/
.. _faker_healthcare: https://pypi.org/project/faker-healthcare-provider/
.. _faker_marketdata: https://pypi.org/project/faker-marketdata/
.. _faker_microservice: https://pypi.org/project/faker-microservice/
.. _faker_music: https://pypi.org/project/faker_music/
.. _faker-observability-provider: https://pypi.org/project/faker-observability-provider/
.. _mdgen: https://pypi.org/project/mdgen/
.. _faker_pyspark: https://pypi.org/project/faker-pyspark/
.. _faker_vehicle: https://pypi.org/project/faker-vehicle/
.. _faker_web: https://pypi.org/project/faker_web/
.. _faker_wifi_essid: https://pypi.org/project/faker-wifi-essid/
.. _optional_faker: https://pypi.org/project/optional_faker
.. _presidio-evaluator: https://pypi.org/project/presidio-evaluator
.. _faker-security: https://pypi.org/project/faker-security/
.. _faker_researcher_ids: https://pypi.org/project/faker-researcher-ids/
.. _faker-galactic: https://pypi.org/project/faker-galactic/
.. _faker-ja-extended: https://pypi.org/project/faker-ja-extended/
.. _faker-vedic-astrology: https://pypi.org/project/faker-vedic-astrology-birth-chart/
.. _Paymos: https://paymos.io/
.. _faker-paymos: https://pypi.org/project/faker-paymos/
