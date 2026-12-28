import os
import platform
import random
import re
import sys
import time
import unittest
import unittest.mock
import zoneinfo

from datetime import date, datetime
from datetime import time as datetime_time
from datetime import timedelta, tzinfo

import freezegun
import pytest

from faker import Faker
from faker.providers.date_time import Provider as DatetimeProvider
from faker.providers.date_time import change_year
from faker.providers.date_time.ar_AA import Provider as ArProvider
from faker.providers.date_time.ar_DZ import Provider as DzProvider
from faker.providers.date_time.ar_EG import Provider as EgProvider
from faker.providers.date_time.az_AZ import Provider as AzAzProvider
from faker.providers.date_time.bn_BD import Provider as BnBdProvider
from faker.providers.date_time.cs_CZ import Provider as CsCzProvider
from faker.providers.date_time.de_AT import Provider as DeAtProvider
from faker.providers.date_time.de_DE import Provider as DeDeProvider
from faker.providers.date_time.el_GR import Provider as ElGrProvider
from faker.providers.date_time.es_ES import Provider as EsEsProvider
from faker.providers.date_time.fr_DZ import Provider as FrDzProvider
from faker.providers.date_time.fr_FR import Provider as FrFrProvider
from faker.providers.date_time.gu_IN import Provider as GuINProvider
from faker.providers.date_time.hy_AM import Provider as HyAmProvider
from faker.providers.date_time.it_IT import Provider as ItItProvider
from faker.providers.date_time.ja_JP import Provider as JaJpProvider
from faker.providers.date_time.ka_GE import Provider as KaGeProvider
from faker.providers.date_time.mk_MK import Provider as MkMKProvider
from faker.providers.date_time.mr_IN import Provider as MrINProvider
from faker.providers.date_time.nl_NL import Provider as NlProvider
from faker.providers.date_time.no_NO import Provider as NoNoProvider
from faker.providers.date_time.pl_PL import Provider as PlProvider
from faker.providers.date_time.pt_BR import Provider as PtBrProvider
from faker.providers.date_time.pt_PT import Provider as PtPtProvider
from faker.providers.date_time.ro_RO import Provider as RoRoProvider
from faker.providers.date_time.ru_RU import Provider as RuProvider
from faker.providers.date_time.sk_SK import Provider as SkSkProvider
from faker.providers.date_time.sl_SI import Provider as SlSiProvider
from faker.providers.date_time.ta_IN import Provider as TaInProvider
from faker.providers.date_time.tr_TR import Provider as TrTrProvider
from faker.providers.date_time.uz_UZ import Provider as UzUzProvider
from faker.providers.date_time.vi_VN import Provider as ViVNProvider
from faker.providers.date_time.zh_CN import Provider as ZhCnProvider
from faker.providers.date_time.zh_TW import Provider as ZhTwProvider


def is64bit():
    return sys.maxsize > 2**32


class UTC(tzinfo):
    """
    UTC implementation taken from Python's docs.
    """

    def __repr__(self):
        return "<UTC>"

    def utcoffset(self, dt):
        return timedelta(0)

    def tzname(self, dt):
        return "UTC"

    def dst(self, dt):
        return timedelta(0)


utc = UTC()


class TestAr(unittest.TestCase):
    def test_ar_aa(self):
        fake = Faker("ar")
        Faker.seed(0)

        # AM/PM
        assert fake.am_pm() in ArProvider.AM_PM.values()
        # Day of week
        assert fake.century() in ArProvider.centuries
        # Month name
        assert (fake.month_name()) in (ArProvider.MONTH_NAMES.values())
        # Day of week
        assert (fake.day_of_week()) in (ArProvider.DAY_NAMES.values())

    def test_ar_dz(self):
        fake = Faker("ar_DZ")
        Faker.seed(0)

        assert fake.am_pm() in ArProvider.AM_PM.values()
        assert fake.century() in ArProvider.centuries
        assert (fake.day_of_week()) in (ArProvider.DAY_NAMES.values())
        assert (fake.month_name()) in (DzProvider.MONTH_NAMES.values())

    def test_ar_eg(self):
        fake = Faker("ar_EG")
        Faker.seed(0)

        # AM/PM
        assert fake.am_pm() in ArProvider.AM_PM.values()
        # Day of week
        assert fake.century() in ArProvider.centuries
        # Day of week
        assert (fake.day_of_week()) in (ArProvider.DAY_NAMES.values())
        # Month name
        assert (fake.month_name()) in (EgProvider.MONTH_NAMES.values())
        # Month name
        assert (fake.month_name()) not in (ArProvider.MONTH_NAMES.values())


class TestAzAz(unittest.TestCase):
    """Test az_AZ date_time provider methods"""

    def setUp(self):
        self.fake = Faker("az_AZ")
        Faker.seed(0)

    def test_day(self):
        day = self.fake.day_of_week()
        assert day in AzAzProvider.DAY_NAMES.values()

    def test_month(self):
        month = self.fake.month_name()
        assert month in AzAzProvider.MONTH_NAMES.values()


class TestBnBd(unittest.TestCase):
    def setUp(self):
        self.fake = Faker("bn_BD")
        Faker.seed(0)

    def test_day(self):
        day = self.fake.day_of_week()
        assert day in BnBdProvider.DAY_NAMES.values()

    def test_month(self):
        month = self.fake.month_name()
        assert month in BnBdProvider.MONTH_NAMES.values()


class TestCsCz(unittest.TestCase):
    def setUp(self):
        self.fake = Faker("cs_CZ")
        Faker.seed(0)

    def test_day(self):
        day = self.fake.day_of_week()
        assert day in CsCzProvider.DAY_NAMES.values()

    def test_month(self):
        month = self.fake.month_name()
        assert month in CsCzProvider.MONTH_NAMES.values()


@pytest.mark.parametrize(
    "period,period_start,next_period_start",
    [
        ("month", date(2026, 11, 1), date(2026, 12, 1)),
        ("year", date(2026, 1, 1), date(2027, 1, 1)),
        ("decade", date(2020, 1, 1), date(2030, 1, 1)),
        pytest.param(
            "century",
            date(2000, 1, 1),
            date(2100, 1, 1),
            marks=pytest.mark.skipif(not is64bit(), reason="requires 64bit"),
        ),
    ],
)
class TestCurrentDatePeriodBounds:
    def test_last_day_remains_reachable(self, period, period_start, next_period_start):
        fake = Faker()
        fake.seed_instance(0)

        with freezegun.freeze_time(next_period_start - timedelta(days=2)):
            result = getattr(fake, f"date_this_{period}")(before_today=False, after_today=True)

        assert result == next_period_start - timedelta(days=1)

    @pytest.mark.parametrize("before_today,after_today", [(True, False), (False, True), (True, True), (False, False)])
    def test_last_day_of_period(self, period, period_start, next_period_start, before_today, after_today):
        today = next_period_start - timedelta(days=1)
        fake = Faker()
        fake.seed_instance(105502)

        with freezegun.freeze_time(today):
            result = getattr(fake, f"date_this_{period}")(before_today=before_today, after_today=after_today)

        assert isinstance(result, date)
        assert period_start <= result < next_period_start
        if not before_today:
            assert result >= today
        if not after_today:
            assert result <= today

    @pytest.mark.parametrize("before_today", [False, True])
    def test_inclusive_upper_bound(self, period, period_start, next_period_start, before_today, monkeypatch):
        fake = Faker()
        monkeypatch.setattr(fake.random, "randint", lambda start, end: end)
        monkeypatch.setattr(fake.random, "uniform", lambda start, end: end)

        with freezegun.freeze_time(next_period_start - timedelta(days=1)):
            result = getattr(fake, f"date_this_{period}")(before_today=before_today, after_today=True)

        assert period_start <= result < next_period_start


@pytest.mark.parametrize(
    "period,period_start,next_period_start",
    [
        ("month", datetime(2026, 11, 1), datetime(2026, 12, 1)),
        ("year", datetime(2026, 1, 1), datetime(2027, 1, 1)),
        ("decade", datetime(2020, 1, 1), datetime(2030, 1, 1)),
        pytest.param(
            "century",
            datetime(2000, 1, 1),
            datetime(2100, 1, 1),
            marks=pytest.mark.skipif(not is64bit(), reason="requires 64bit"),
        ),
    ],
)
@pytest.mark.parametrize("tz", [None, utc, zoneinfo.ZoneInfo("Asia/Tokyo")])
class TestCurrentPeriodBounds:
    @pytest.mark.parametrize("before_now,after_now", [(True, False), (False, True), (True, True), (False, False)])
    def test_last_second_of_period(self, period, period_start, next_period_start, tz, before_now, after_now):
        period_start = period_start.replace(tzinfo=tz)
        next_period_start = next_period_start.replace(tzinfo=tz)
        now = next_period_start - timedelta(seconds=1)
        fake = Faker()
        fake.seed_instance(0)

        with freezegun.freeze_time(now):
            result = getattr(fake, f"date_time_this_{period}")(before_now=before_now, after_now=after_now, tzinfo=tz)

        assert period_start <= result < next_period_start
        assert result.tzinfo == tz
        if not before_now:
            assert result >= now
        if not after_now:
            assert result <= now

    @pytest.mark.parametrize("before_now", [False, True])
    def test_inclusive_upper_bound(self, period, period_start, next_period_start, tz, before_now, monkeypatch):
        period_start = period_start.replace(tzinfo=tz)
        next_period_start = next_period_start.replace(tzinfo=tz)
        fake = Faker()
        # Select the inclusive endpoint on either platform's random number generator.
        monkeypatch.setattr(fake.random, "randint", lambda start, end: end)
        monkeypatch.setattr(fake.random, "uniform", lambda start, end: end)

        with freezegun.freeze_time(next_period_start - timedelta(seconds=1)):
            result = getattr(fake, f"date_time_this_{period}")(before_now=before_now, after_now=True, tzinfo=tz)

        assert period_start <= result < next_period_start
        assert result.tzinfo == tz


class TestDateTime(unittest.TestCase):
    def setUp(self):
        self.fake = Faker()
        Faker.seed(0)

    def assertBetween(self, date, start_date, end_date):
        assert date <= end_date
        assert date >= start_date

    def test_date(self):
        date_format = "%Y-%m-%d"
        date_string = self.fake.date(pattern=date_format)
        assert isinstance(date_string, str)
        assert isinstance(datetime.strptime(date_string, date_format), datetime)

    def test_day(self):
        day = self.fake.day_of_week()
        assert isinstance(day, str)

    def test_month(self):
        month = self.fake.month()
        assert isinstance(month, str)

    def test_past_datetime(self):
        past_datetime = self.fake.past_datetime()
        assert past_datetime < datetime.now()

    def test_past_date(self):
        past_date = self.fake.past_date()
        assert past_date < date.today()

    def test_future_datetime(self):
        future_datetime, now = self.fake.future_datetime(), datetime.now()
        assert future_datetime > now

    def test_future_date(self):
        future_date = self.fake.future_date()
        assert future_date > date.today()

    def test_parse_date_time(self):
        timestamp = DatetimeProvider._parse_date_time("+30d")
        now = DatetimeProvider._parse_date_time("now")
        assert timestamp > now
        delta = timedelta(days=30)
        from_delta = DatetimeProvider._parse_date_time(delta)
        from_int = DatetimeProvider._parse_date_time(timestamp)

        assert datetime.fromtimestamp(from_delta).date() == (datetime.fromtimestamp(timestamp).date())

        assert datetime.fromtimestamp(from_int).date() == (datetime.fromtimestamp(timestamp).date())

    def test_parse_date(self):
        parsed = DatetimeProvider._parse_date("+30d")
        now = DatetimeProvider._parse_date("now")
        today = DatetimeProvider._parse_date("today")
        assert isinstance(parsed, date)
        assert isinstance(now, date)
        assert isinstance(today, date)
        assert today == date.today()
        assert now == today
        assert parsed == today + timedelta(days=30)
        assert DatetimeProvider._parse_date(datetime.now()) == today
        assert DatetimeProvider._parse_date(parsed) == parsed
        assert DatetimeProvider._parse_date(30) == parsed
        assert DatetimeProvider._parse_date(timedelta(days=30)) == parsed

    def test_timezone_conversion(self):
        from faker.providers.date_time import datetime_to_timestamp

        now = datetime.now(utc).replace(microsecond=0)
        timestamp = datetime_to_timestamp(now)
        now_back = datetime.fromtimestamp(timestamp, utc)
        assert now == now_back

        today = date.today()
        timestamp = datetime_to_timestamp(today)
        today_back = datetime.fromtimestamp(timestamp, utc).date()
        assert today == today_back

    def test_pytimezone(self):
        pytz = self.fake.pytimezone()
        assert isinstance(pytz, zoneinfo.ZoneInfo)

    def test_pytimezone_usable(self):
        pytz = self.fake.pytimezone()
        date = datetime(2000, 1, 1, tzinfo=pytz)
        assert date.tzinfo == pytz

    def test_pytimezone_tzdata_missing_error(self):
        """Test that helpful error is raised when tzdata is needed but missing."""
        from unittest.mock import patch

        # Mock ZoneInfo to raise ZoneInfoNotFoundError
        with patch("zoneinfo.ZoneInfo") as mock_zoneinfo:
            mock_zoneinfo.side_effect = zoneinfo.ZoneInfoNotFoundError("America/New_York")

            # Should raise ImportError with helpful message
            with pytest.raises(ImportError) as exc_info:
                self.fake.pytimezone()

            error_msg = str(exc_info.value)
            # Verify error message contains helpful information
            assert "tzdata" in error_msg.lower()
            assert "faker[tzdata]" in error_msg
            assert "pip install" in error_msg.lower()
            # Verify it explains what tzdata is
            assert "timezone" in error_msg.lower()

    def test_datetimes_with_and_without_tzinfo(self):
        assert self.fake.date_time().tzinfo is None
        assert self.fake.date_time(utc).tzinfo == utc

        assert self.fake.date_time_ad().tzinfo is None
        assert self.fake.date_time_ad(utc).tzinfo == utc

        assert not self.fake.iso8601().endswith("+00:00")
        assert self.fake.iso8601(utc).endswith("+00:00")
        assert self.fake.iso8601()[10] == "T"
        assert len(self.fake.iso8601(timespec="hours")) == 13
        assert len(self.fake.iso8601(timespec="minutes")) == 16
        assert len(self.fake.iso8601(timespec="seconds")) == 19
        assert len(self.fake.iso8601(timespec="milliseconds")) == 23
        assert len(self.fake.iso8601(timespec="microseconds")) == 26
        # frequently used RFC 3339 separators
        assert self.fake.iso8601(tzinfo=utc, sep="t")[10] == "t"
        assert self.fake.iso8601(tzinfo=utc, sep=" ")[10] == " "
        assert self.fake.iso8601(tzinfo=utc, sep="_")[10] == "_"

    @pytest.mark.skipif(
        not sys.platform.startswith("win"),
        reason="windows does not support sub second precision",
    )
    def test_iso8601_fractional_seconds_win(self):
        assert len(self.fake.iso8601()) == 19

    @pytest.mark.skipif(
        sys.platform.startswith("win"),
        reason="non windows does support sub second precision",
    )
    def test_iso8601_fractional_seconds_non_win(self):
        assert len(self.fake.iso8601()) == 26

    def test_date_object(self):
        assert isinstance(self.fake.date_object(), date)

    def test_time_object(self):
        assert isinstance(self.fake.time_object(), datetime_time)

    def test_timedelta(self):
        delta = self.fake.time_delta(end_datetime=timedelta(seconds=60))
        assert delta.seconds <= 60

        delta = self.fake.time_delta(end_datetime=timedelta(seconds=-60))
        assert delta.seconds >= -60

        delta = self.fake.time_delta(end_datetime="+60s")
        assert delta.seconds <= 60

        delta = self.fake.time_delta(end_datetime="-60s")
        assert delta.seconds >= 60

        delta = self.fake.time_delta(end_datetime="now")
        assert delta.seconds <= 0

        delta = self.fake.time_delta()
        assert delta.seconds <= 0

    def test_date_time_between_dates(self):
        timestamp_start = random.randint(0, 2000000000)
        timestamp_end = timestamp_start + 1

        datetime_start = datetime.fromtimestamp(timestamp_start)
        datetime_end = datetime.fromtimestamp(timestamp_end)

        random_date = self.fake.date_time_between_dates(datetime_start, datetime_end)
        assert datetime_start <= random_date
        assert datetime_end >= random_date

    def test_date_time_between_dates_with_no_date_overlap(self):
        with pytest.raises(ValueError):
            self.fake.date_time_between_dates("-1y", "-2y")

    def test_date_time_between_dates_with_tzinfo(self):
        timestamp_start = random.randint(0, 2000000000)
        timestamp_end = timestamp_start + 1

        datetime_start = datetime.fromtimestamp(timestamp_start, utc)
        datetime_end = datetime.fromtimestamp(timestamp_end, utc)

        random_date_naive = self.fake.date_time_between_dates(datetime_start, datetime_end)
        with pytest.raises(TypeError):
            datetime_start <= random_date_naive

        random_date = self.fake.date_time_between_dates(datetime_start, datetime_end, utc)
        assert datetime_start <= random_date
        assert datetime_end >= random_date

    @pytest.mark.skipif(platform.system() == "Windows", reason="Windows does not support setting the local timezone")
    def test_date_time_between_dates_with_tzinfo_and_relative_bounds(self):
        # Relative bounds are resolved against ``datetime.now(tzinfo)``, so the result must
        # land inside the requested window whatever the machine timezone is. A machine east
        # of ``tzinfo`` inverts the window, a machine west of it widens it. The window is
        # deliberately tiny so the assertion cannot pass by chance.
        # Do not freeze the clock here: freezegun ignores ``TZ``, which is the whole point.
        for local_tz in ("America/New_York", "Asia/Tokyo"):
            os.environ["TZ"] = local_tz
            time.tzset()
            try:
                for _ in range(5):
                    before = datetime.now(utc)
                    random_date = self.fake.date_time_between_dates("-1m", "now", tzinfo=utc)
                    after = datetime.now(utc)

                    assert before - timedelta(minutes=1) <= random_date <= after
            finally:
                del os.environ["TZ"]
                time.tzset()

    def test_past_datetime_within_second(self):
        # Should not raise a ``ValueError``
        self.fake.past_datetime(start_date="+1s")

    def test_date_between_dates(self):
        date_end = date.today()
        date_start = date_end - timedelta(days=10)

        random_date = self.fake.date_between_dates(date_start, date_end)
        assert date_start <= random_date
        assert date_end >= random_date

    def test_date_time_between_long_past_dates(self):
        random_date = self.fake.date_between("-100y", "-50y")
        assert random_date

    def _datetime_to_time(self, value):
        return int(time.mktime(value.timetuple()))

    @unittest.skipUnless(is64bit(), "requires 64bit")
    def test_date_time_this_period(self):
        # test century
        this_century_start = self._datetime_to_time(
            datetime(datetime.now().year - (datetime.now().year % 100), 1, 1),
        )

        assert self._datetime_to_time(self.fake.date_time_this_century(after_now=False)) <= self._datetime_to_time(
            datetime.now()
        )
        assert self._datetime_to_time(
            self.fake.date_time_this_century(before_now=False, after_now=True)
        ) >= self._datetime_to_time(datetime.now())
        assert (
            self._datetime_to_time(self.fake.date_time_this_century(before_now=True, after_now=True))
            >= this_century_start
        )

        # test decade
        this_decade_start = self._datetime_to_time(
            datetime(datetime.now().year - (datetime.now().year % 10), 1, 1),
        )

        assert self._datetime_to_time(self.fake.date_time_this_decade(after_now=False)) <= self._datetime_to_time(
            datetime.now()
        )
        assert self._datetime_to_time(
            self.fake.date_time_this_decade(before_now=False, after_now=True)
        ) >= self._datetime_to_time(datetime.now())
        assert self._datetime_to_time(
            self.fake.date_time_this_decade(before_now=False, after_now=False)
        ) == self._datetime_to_time(datetime.now())
        assert (
            self._datetime_to_time(self.fake.date_time_this_decade(before_now=True, after_now=True))
            >= this_decade_start
        )
        # test year
        assert self._datetime_to_time(self.fake.date_time_this_year(after_now=False)) <= self._datetime_to_time(
            datetime.now()
        )
        assert self._datetime_to_time(
            self.fake.date_time_this_year(before_now=False, after_now=True)
        ) >= self._datetime_to_time(datetime.now())
        assert self._datetime_to_time(
            self.fake.date_time_this_year(before_now=False, after_now=False)
        ) == self._datetime_to_time(datetime.now())
        # test month
        assert self._datetime_to_time(self.fake.date_time_this_month(after_now=False)) <= self._datetime_to_time(
            datetime.now()
        )
        assert self._datetime_to_time(
            self.fake.date_time_this_month(before_now=False, after_now=True)
        ) >= self._datetime_to_time(datetime.now())
        assert self._datetime_to_time(
            self.fake.date_time_this_month(before_now=False, after_now=False)
        ) == self._datetime_to_time(datetime.now())

    @unittest.skipUnless(is64bit(), "requires 64bit")
    def test_date_time_this_period_with_tzinfo(self):
        # ensure all methods provide timezone aware datetimes
        with pytest.raises(TypeError):
            self.fake.date_time_this_century(before_now=False, after_now=True, tzinfo=utc) >= datetime.now()
        with pytest.raises(TypeError):
            self.fake.date_time_this_decade(after_now=False, tzinfo=utc) <= datetime.now()
        with pytest.raises(TypeError):
            self.fake.date_time_this_year(after_now=False, tzinfo=utc) <= datetime.now()
        with pytest.raises(TypeError):
            self.fake.date_time_this_month(after_now=False, tzinfo=utc) <= datetime.now()

        # test century
        assert self.fake.date_time_this_century(after_now=False, tzinfo=utc) <= datetime.now(utc)
        assert self.fake.date_time_this_century(before_now=False, after_now=True, tzinfo=utc) >= datetime.now(utc)
        assert self.fake.date_time_this_century(before_now=False, after_now=False, tzinfo=utc).replace(
            second=0, microsecond=0
        ) == datetime.now(utc).replace(second=0, microsecond=0)
        # test decade
        assert self.fake.date_time_this_decade(after_now=False, tzinfo=utc) <= datetime.now(utc)
        assert self.fake.date_time_this_decade(before_now=False, after_now=True, tzinfo=utc) >= datetime.now(utc)

        assert self.fake.date_time_this_decade(before_now=False, after_now=False, tzinfo=utc).replace(
            second=0, microsecond=0
        ) == datetime.now(utc).replace(second=0, microsecond=0)
        # test year
        assert self.fake.date_time_this_year(after_now=False, tzinfo=utc) <= datetime.now(utc)
        assert self.fake.date_time_this_year(before_now=False, after_now=True, tzinfo=utc) >= datetime.now(utc)
        assert self.fake.date_time_this_year(before_now=False, after_now=False, tzinfo=utc).replace(
            second=0, microsecond=0
        ) == datetime.now(utc).replace(second=0, microsecond=0)
        assert self.fake.date_time_this_year(before_now=True, after_now=True, tzinfo=utc).year == datetime.now(utc).year
        # test month
        assert self.fake.date_time_this_month(after_now=False, tzinfo=utc) <= datetime.now(utc)
        assert self.fake.date_time_this_month(before_now=False, after_now=True, tzinfo=utc) >= datetime.now(utc)
        assert self.fake.date_time_this_month(before_now=False, after_now=False, tzinfo=utc).replace(
            second=0, microsecond=0
        ) == datetime.now(utc).replace(second=0, microsecond=0)
        assert (
            self.fake.date_time_this_month(before_now=True, after_now=True, tzinfo=utc).month == datetime.now(utc).month
        ) and (
            self.fake.date_time_this_month(before_now=True, after_now=True, tzinfo=utc).year == datetime.now(utc).year
        )

    @unittest.skipUnless(is64bit(), "requires 64bit")
    def test_date_this_period(self):
        # test century
        assert (
            self.fake.date_this_century(before_today=True, after_today=True).strftime("%G")[:2]
            == datetime.now().strftime("%G")[:2]
        )
        assert self.fake.date_this_century(after_today=False) <= date.today()
        assert self.fake.date_this_century(before_today=False, after_today=True) >= date.today()
        assert self.fake.date_this_century(before_today=False, after_today=False) == date.today()
        # test decade
        assert (
            self.fake.date_this_decade(before_today=True, after_today=True).strftime("%G")[:3]
            == datetime.now().strftime("%G")[:3]
        )
        assert self.fake.date_this_decade(after_today=False) <= date.today()
        assert self.fake.date_this_decade(before_today=False, after_today=True) >= date.today()
        assert self.fake.date_this_decade(before_today=False, after_today=False) == date.today()
        # test year
        assert self.fake.date_this_year(before_today=True, after_today=True).year == datetime.now().year
        assert self.fake.date_this_year(after_today=False) <= date.today()
        assert self.fake.date_this_year(before_today=False, after_today=True) >= date.today()
        assert self.fake.date_this_year(before_today=False, after_today=False) == date.today()
        # test month
        assert (self.fake.date_this_month(before_today=True, after_today=True).month == datetime.now().month) and (
            self.fake.date_this_month(before_today=True, after_today=True).year == datetime.now().year
        )
        assert self.fake.date_this_month(after_today=False) <= date.today()
        assert self.fake.date_this_month(before_today=False, after_today=True) >= date.today()
        assert self.fake.date_this_month(before_today=False, after_today=False) == date.today()

    def test_date_time_between(self):
        now = datetime.now()
        _30_years_ago = change_year(now, -30)
        _20_years_ago = change_year(now, -20)

        random_datetime = self.fake.date_time_between(start_date="-30y", end_date="-20y")
        assert isinstance(random_datetime, datetime)
        self.assertBetween(random_datetime, _30_years_ago, _20_years_ago)

        now = datetime.now(tz=utc)
        _30_years_ago = change_year(now, -30)
        _20_years_ago = change_year(now, -20)

        random_datetime = self.fake.date_time_between(start_date="-30y", end_date="-20y", tzinfo=utc)
        assert isinstance(random_datetime, datetime)
        self.assertBetween(random_datetime, _30_years_ago, _20_years_ago)

    def test_date_time_between_equal_bounds(self):
        for tz in (None, utc, zoneinfo.ZoneInfo("Asia/Tokyo")):
            with self.subTest(tz=tz):
                bound = datetime(2024, 1, 1, tzinfo=tz)
                assert self.fake.date_time_between(bound, bound, tzinfo=tz) == bound

    def test_date_time_between_equal_timestamp_bounds(self):
        for timestamp in (-1, 0, 1704067200):
            with self.subTest(timestamp=timestamp):
                expected = datetime(1970, 1, 1) + timedelta(seconds=timestamp)
                assert self.fake.date_time_between(timestamp, timestamp) == expected

    @freezegun.freeze_time("2024-01-01 12:00:00")
    def test_date_time_between_equal_relative_bounds(self):
        assert self.fake.date_time_between("now", "now") == datetime(2024, 1, 1, 12)

    def test_date_time_between_one_second_bounds(self):
        start = datetime(2024, 1, 1)
        end = start + timedelta(seconds=1)
        for _ in range(10):
            assert start <= self.fake.date_time_between(start, end) <= end

    def test_date_between(self):
        today = date.today()
        _30_years_ago = change_year(today, -30)
        _20_years_ago = change_year(today, -20)

        random_date = self.fake.date_between(start_date="-30y", end_date="-20y")

        assert isinstance(random_date, date)
        self.assertBetween(random_date, _30_years_ago, _20_years_ago)

    def test_date_between_months(self):
        today = date.today()
        _2_months_ago = today - timedelta(days=2 * (365.24 / 12))
        _9_months_ago = today - timedelta(days=9 * (365.24 / 12))

        random_date = self.fake.date_between(start_date="-9M", end_date="-2M")

        assert isinstance(random_date, date)
        self.assertBetween(random_date, _9_months_ago, _2_months_ago)

    def test_parse_timedelta(self):
        from faker.providers.date_time import Provider

        td = timedelta(days=7)
        seconds = Provider._parse_timedelta(td)
        assert seconds == 604800

        seconds = Provider._parse_timedelta("+1w")
        assert seconds == 604800

        seconds = Provider._parse_timedelta("+1y")
        assert seconds == 31556736

        with pytest.raises(ValueError):
            Provider._parse_timedelta("foobar")

    def test_time_series(self):
        series = list(self.fake.time_series())
        assert len(series), 30
        assert series[1][0] - series[0][0], timedelta(days=1)

        uniform = lambda dt: random.uniform(0, 5)  # noqa
        series = list(self.fake.time_series("now", "+1w", "+1d", uniform))
        assert len(series), 7
        assert series[1][0] - series[0][0], timedelta(days=1)

        end = datetime.now() + timedelta(days=7)
        series = list(self.fake.time_series("now", end, "+1d", uniform))
        assert len(series), 7
        assert series[1][0] - series[0][0], timedelta(days=1)

        assert series[-1][0] <= end

        with pytest.raises(ValueError):
            list(self.fake.time_series("+1w", "now", "+1d", uniform))

        with pytest.raises(ValueError):
            list(self.fake.time_series("now", "+1w", "+1d", "uniform"))

        series = list(self.fake.time_series("now", end, "+1d", uniform, tzinfo=utc))
        assert len(series), 7
        assert series[1][0] - series[0][0], timedelta(days=1)

        # avoid microseconds as provider's internal parsing uses POSIX timestamps which only have second granularity
        end = datetime.now(utc).replace(microsecond=0)
        start = end - timedelta(days=15)

        series = list(self.fake.time_series(start_date=start, end_date=end, tzinfo=start.tzinfo))
        assert series[0][0] == start

    def test_time_series_nonpositive_precision(self):
        for precision in (0, -1, -0.5, "-1d", timedelta(0), timedelta(seconds=-1)):
            with self.subTest(precision=precision):
                series = self.fake.time_series(0, 10, precision=precision, tzinfo=utc)
                with pytest.raises(ValueError, match="`precision` must be greater than zero"):
                    next(series)

    def test_time_series_fractional_precision(self):
        series = list(self.fake.time_series(0, 1, precision=0.25, tzinfo=utc, distrib=lambda dt: dt.microsecond))
        assert [value for _, value in series] == [0, 250000, 500000, 750000]
        assert [dt for dt, _ in series] == [
            datetime(1970, 1, 1, tzinfo=utc) + timedelta(seconds=step / 4) for step in range(4)
        ]

    def test_time_series_equal_bounds(self):
        assert list(self.fake.time_series(0, 0, tzinfo=utc)) == []

    def test_unix_time(self):
        from faker.providers.date_time import datetime_to_timestamp

        for _ in range(100):
            now = datetime.now().replace(microsecond=0)
            epoch_start = datetime(1970, 1, 1, tzinfo=utc)

            # Ensure doubly-constrained unix_times are generated correctly
            start_datetime = datetime(2001, 1, 1, tzinfo=utc)
            end_datetime = datetime(2001, 1, 2, tzinfo=utc)

            constrained_unix_time = self.fake.unix_time(end_datetime=end_datetime, start_datetime=start_datetime)

            self.assertIsInstance(constrained_unix_time, (int, float))
            self.assertBetween(
                constrained_unix_time,
                datetime_to_timestamp(start_datetime),
                datetime_to_timestamp(end_datetime),
            )

            # Ensure relative unix_times partially-constrained by a start time are generated correctly
            one_day_ago = datetime.today() - timedelta(days=1)

            recent_unix_time = self.fake.unix_time(start_datetime=one_day_ago)

            self.assertIsInstance(recent_unix_time, (int, float))
            self.assertBetween(
                recent_unix_time,
                datetime_to_timestamp(one_day_ago),
                datetime_to_timestamp(now),
            )

            # Ensure relative unix_times partially-constrained by an end time are generated correctly
            one_day_after_epoch_start = datetime(1970, 1, 2, tzinfo=utc)

            distant_unix_time = self.fake.unix_time(end_datetime=one_day_after_epoch_start)

            self.assertIsInstance(distant_unix_time, (int, float))
            self.assertBetween(
                distant_unix_time,
                datetime_to_timestamp(epoch_start),
                datetime_to_timestamp(one_day_after_epoch_start),
            )

            # Ensure wide-open unix_times are generated correctly
            self.fake.unix_time()

            self.assertIsInstance(constrained_unix_time, (int, float))
            self.assertBetween(constrained_unix_time, 0, datetime_to_timestamp(now))

            # Ensure it does not throw error with startdate='now' for machines with negative offset
            if platform.system() != "Windows":
                os.environ["TZ"] = "Europe/Paris"
                time.tzset()
            self.fake.unix_time(start_datetime="now")
            if platform.system() != "Windows":
                del os.environ["TZ"]

    @pytest.mark.skipif(
        not sys.platform.startswith("win"),
        reason="windows does not support sub second precision",
    )
    def test_unix_time_win(self):
        unix_time = self.fake.unix_time()
        assert isinstance(unix_time, float)
        assert unix_time % 1 == 0.0

    @pytest.mark.skipif(
        sys.platform.startswith("win"),
        reason="non windows does support sub second precision",
    )
    def test_unix_time_non_win(self):
        unix_time = self.fake.unix_time()
        assert isinstance(unix_time, float)

    def test_change_year(self):
        _2020_06_01 = datetime.strptime("2020-06-01", "%Y-%m-%d")
        _20_years_ago = change_year(_2020_06_01, -20)
        self.assertEqual(_20_years_ago.strftime("%Y-%m-%d"), "2000-06-01")
        # Verify a leap day
        today = datetime.strptime("2020-02-29", "%Y-%m-%d")
        with self.assertRaises(ValueError):
            _11_years_ago = today.replace(year=11)
        _11_years_ago = change_year(today, -11)
        self.assertEqual(_11_years_ago.strftime("%Y-%m-%d"), "2009-03-01")
        # 0 is an invalid year, so it should still raise a ValueError
        with self.assertRaises(ValueError):
            change_year(today, -today.year)


class TestDateTimeMicrosecondBounds(unittest.TestCase):
    def setUp(self):
        self.fake = Faker()
        self.fake.seed_instance(31)

    def test_fractional_datetime_bounds(self):
        start = datetime(2024, 2, 20, 12, 0, 0, 250000)
        for method in (self.fake.date_time_between, self.fake.date_time_between_dates):
            for width in (0.5, 10):
                end = start + timedelta(seconds=width)
                with self.subTest(method=method.__name__, width=width):
                    self.fake.seed_instance(31)
                    result = method(start, end)
                    assert start <= result <= end

    def test_fractional_bounds_across_dates_and_timezones(self):
        tokyo = zoneinfo.ZoneInfo("Asia/Tokyo")
        for base in (
            datetime(1960, 1, 1, 12),
            datetime(1969, 12, 31, 23, 59, 59),
            datetime(2024, 2, 20, 12),
            datetime(9999, 12, 30, 12),
        ):
            for tz in (None, utc, tokyo):
                for delta in (
                    timedelta(0),
                    timedelta(microseconds=1),
                    timedelta(microseconds=500000),
                    timedelta(seconds=10),
                ):
                    start = base.replace(microsecond=250000, tzinfo=tz)
                    end = start + delta
                    for method in (self.fake.date_time_between, self.fake.date_time_between_dates):
                        with self.subTest(base=base, tz=tz, delta=delta, method=method.__name__):
                            result = method(start, end, tzinfo=tz)
                            assert start <= result <= end
                            assert result.tzinfo == tz
                            if delta == timedelta(0):
                                assert result == start

    def test_fractional_bounds_are_inclusive(self):
        start = datetime(1969, 12, 31, 23, 59, 59, 999999)
        end = datetime(1970, 1, 1, 0, 0, 0, 1)
        for method in (self.fake.date_time_between, self.fake.date_time_between_dates):
            for index, expected in enumerate((start, end)):
                with self.subTest(method=method.__name__, expected=expected):
                    with unittest.mock.patch.object(
                        self.fake.random, "randint", side_effect=lambda low, high: (low, high)[index]
                    ):
                        assert method(start, end) == expected

    def test_fractional_bounds_convert_timezones(self):
        tokyo = zoneinfo.ZoneInfo("Asia/Tokyo")
        start = datetime(2024, 2, 20, 21, 0, 0, 250000, tzinfo=tokyo)
        end = start + timedelta(seconds=2)
        expected_start = datetime(2024, 2, 20, 12, 0, 0, 250000)
        expected_end = expected_start + timedelta(seconds=2)
        for method in (self.fake.date_time_between, self.fake.date_time_between_dates):
            with self.subTest(method=method.__name__):
                naive = method(start, end)
                assert expected_start <= naive <= expected_end
                aware = method(start, end, tzinfo=utc)
                assert aware.tzinfo == utc
                assert start <= aware <= end

    @freezegun.freeze_time("2024-02-20 12:00:00.750000")
    def test_fractional_bounds_with_mixed_input_types(self):
        now = datetime(2024, 2, 20, 12, 0, 0, 750000)
        timestamp = int((now - datetime(1970, 1, 1)).total_seconds())
        cases = [
            (now, date(2024, 2, 21), now, datetime(2024, 2, 21)),
            (date(2024, 2, 20), now, datetime(2024, 2, 20), now),
            (now, timestamp + 2, now, datetime(2024, 2, 20, 12, 0, 2)),
            (timestamp, now, datetime(2024, 2, 20, 12), now),
            (now, "now", now, now),
            (now, "+1s", now, now + timedelta(seconds=1)),
            (timedelta(seconds=-1), now, now - timedelta(seconds=1), now),
            ("-1s", now, now - timedelta(seconds=1), now),
        ]
        for method in (self.fake.date_time_between, self.fake.date_time_between_dates):
            for start, end, expected_start, expected_end in cases:
                with self.subTest(method=method.__name__, start=start, end=end):
                    result = method(start, end)
                    assert expected_start <= result <= expected_end
                    if expected_start == expected_end:
                        assert result == expected_start

        assert self.fake.date_time_between_dates(now, None) == now

    def test_fractional_bounds_reversed(self):
        start = datetime(2024, 2, 20, 12, 0, 10, 250000)
        end = datetime(2024, 2, 20, 12, 0, 0, 250000)
        with pytest.raises(ValueError):
            self.fake.date_time_between_dates(start, end)

    @freezegun.freeze_time("1999-12-31 23:59:59.500000")
    def test_current_period_during_last_fractional_second(self):
        for period in ("month", "year", "decade", "century"):
            with self.subTest(period=period):
                result = getattr(self.fake, f"date_time_this_{period}")(before_now=False, after_now=True, tzinfo=utc)
                assert result == datetime(1999, 12, 31, 23, 59, 59, tzinfo=utc)


class TestDeAt(unittest.TestCase):
    def setUp(self):
        self.fake = Faker("de_AT")
        Faker.seed(0)

    def test_day(self):
        day = self.fake.day_of_week()
        assert day in DeAtProvider.DAY_NAMES.values()

    def test_month(self):
        month = self.fake.month_name()
        assert month in DeAtProvider.MONTH_NAMES.values()


class TestDeDe(unittest.TestCase):
    def setUp(self):
        self.fake = Faker("de_DE")
        Faker.seed(0)

    def test_day(self):
        day = self.fake.day_of_week()
        assert day in DeDeProvider.DAY_NAMES.values()

    def test_month(self):
        month = self.fake.month_name()
        assert month in DeDeProvider.MONTH_NAMES.values()


class TestElGr(unittest.TestCase):
    def setUp(self):
        self.fake = Faker("el-GR")
        Faker.seed(0)

    def test_day(self):
        day = self.fake.day_of_week()
        assert day in ElGrProvider.DAY_NAMES.values()

    def test_month(self):
        month = self.fake.month_name()
        assert month in ElGrProvider.MONTH_NAMES.values()


class TestEsEs(unittest.TestCase):
    def setUp(self):
        self.fake = Faker("es_ES")
        Faker.seed(0)

    def test_day(self):
        day = self.fake.day_of_week()
        assert day in EsEsProvider.DAY_NAMES.values()

    def test_month(self):
        month = self.fake.month_name()
        assert month in EsEsProvider.MONTH_NAMES.values()


class TestFilPh(unittest.TestCase):
    num_sample_runs = 50

    def setUp(self):
        self.setup_constants()
        self.setup_faker()

    def setup_faker(self):
        self.fake = Faker("fil_PH")
        Faker.seed(0)

    def setup_constants(self):
        from faker.providers.date_time.fil_PH import Provider

        self.day_names = Provider.DAY_NAMES.values()
        self.month_names = Provider.MONTH_NAMES.values()

    def test_PH_of_week(self):
        for _ in range(self.num_sample_runs):
            assert self.fake.day_of_week() in self.day_names

    def test_PH_month_name(self):
        for _ in range(self.num_sample_runs):
            assert self.fake.month_name() in self.month_names


class TestFrCa(unittest.TestCase):
    # Both fr_FR and fr_CA share the same date format so we use the same test suite
    def setUp(self):
        self.fake = Faker("fr-CA")
        Faker.seed(0)

    def test_day(self):
        day = self.fake.day_of_week()
        assert day in FrFrProvider.DAY_NAMES.values()

    def test_month(self):
        day = self.fake.month_name()
        assert day in FrFrProvider.MONTH_NAMES.values()


class TestFrDz(unittest.TestCase):
    def setUp(self):
        self.fake = Faker("fr_DZ")
        Faker.seed(0)

    def test_day(self):
        day = self.fake.day_of_week()
        assert day in FrDzProvider.DAY_NAMES.values()

    def test_month(self):
        day = self.fake.month_name()
        assert day in FrDzProvider.MONTH_NAMES.values()


class TestFrFr(unittest.TestCase):
    def setUp(self):
        self.fake = Faker("fr-FR")
        Faker.seed(0)

    def test_day(self):
        day = self.fake.day_of_week()
        assert day in FrFrProvider.DAY_NAMES.values()

    def test_month(self):
        day = self.fake.month_name()
        assert day in FrFrProvider.MONTH_NAMES.values()


class TestGuIN(unittest.TestCase):
    """Test `gu_IN` (Gujarati) provider for date_time"""

    def setUp(self):
        self.fake = Faker("gu_IN")
        Faker.seed(0)

    def test_day(self):
        day = self.fake.day_of_week()
        assert day in GuINProvider.DAY_NAMES.values()

    def test_month(self):
        month = self.fake.month_name()
        assert month in GuINProvider.MONTH_NAMES.values()

    def test_day_in_guj(self):
        day = self.fake.day_of_week_in_guj()
        assert day in GuINProvider.DAY_NAMES_IN_GUJARATI.values()

    def test_month_in_guj(self):
        """Test `month_in_guj` and `month_names_in_guj` methods"""

        month = self.fake.month_name_in_guj()
        assert month in GuINProvider.MONTH_NAMES_IN_GUJARATI.values()

        month = self.fake.month_in_guj()
        assert month in GuINProvider.MONTH_NAMES_IN_GUJARATI.values()


class TestMrIN(unittest.TestCase):
    """Tests date_time in the mr_IN locale"""

    def setUp(self):
        self.fake = Faker("mr_IN")
        Faker.seed(0)

    def test_day(self):
        day = self.fake.day_of_week()
        assert isinstance(day, str)
        assert day in MrINProvider.DAY_NAMES.values()

    def test_month(self):
        month = self.fake.month_name()
        assert isinstance(month, str)
        assert month in MrINProvider.MONTH_NAMES.values()


class TestHyAm(unittest.TestCase):
    """Tests date_time in the hy_AM locale"""

    def setUp(self):
        self.fake = Faker("hy_AM")
        Faker.seed(0)

    def test_day(self):
        day = self.fake.day_of_week()
        assert isinstance(day, str)
        assert day in HyAmProvider.DAY_NAMES.values()

    def test_month(self):
        month = self.fake.month_name()
        assert isinstance(month, str)
        assert month in HyAmProvider.MONTH_NAMES.values()


class TestItIt(unittest.TestCase):
    def setUp(self):
        self.fake = Faker("it_IT")
        Faker.seed(0)

    def test_day(self):
        day = self.fake.day_of_week()
        assert day in ItItProvider.DAY_NAMES.values()

    def test_month(self):
        month = self.fake.month_name()
        assert month in ItItProvider.MONTH_NAMES.values()


class TestJaJp(unittest.TestCase):
    def setUp(self):
        self.fake = Faker("ja_JP")
        Faker.seed(0)

    def test_day(self):
        day = self.fake.day_of_week()
        assert day in JaJpProvider.DAY_NAMES.values()

    def test_month(self):
        month = self.fake.month_name()
        assert month in JaJpProvider.MONTH_NAMES.values()

    def test_traditional_month(self):
        month = self.fake.traditional_month_name()
        assert month in JaJpProvider.TRADITIONAL_MONTH_NAMES.values()


class TestKaGe(unittest.TestCase):
    """Test Ka_GE date_time provider methods"""

    def setUp(self):
        self.fake = Faker("Ka_GE")
        Faker.seed(0)

    def test_day(self):
        day = self.fake.day_of_week()
        assert isinstance(day, str)
        assert day in KaGeProvider.DAY_NAMES.values()

    def test_month(self):
        month = self.fake.month_name()
        assert isinstance(month, str)
        assert month in KaGeProvider.MONTH_NAMES.values()


class TestKoKR(unittest.TestCase):
    def setUp(self):
        self.fake = Faker("ko_KR")
        Faker.seed(0)

    def test_day(self):
        day = self.fake.day_of_week()
        assert isinstance(day, str)

    def test_month(self):
        month = self.fake.month()
        assert isinstance(month, str)


class TestNlNl(unittest.TestCase):
    def setUp(self):
        self.fake = Faker("nl_NL")
        Faker.seed(0)

    def test_day(self):
        day = self.fake.day_of_week()
        assert day in NlProvider.DAY_NAMES.values()

    def test_month(self):
        month = self.fake.month_name()
        assert month in NlProvider.MONTH_NAMES.values()


class TestNoNo(unittest.TestCase):
    def setUp(self):
        self.fake = Faker("no-NO")
        Faker.seed(0)

    def test_day(self):
        day = self.fake.day_of_week()
        assert day in NoNoProvider.DAY_NAMES.values()

    def test_month(self):
        month = self.fake.month_name()
        assert month in NoNoProvider.MONTH_NAMES.values()


class TestPlPL(unittest.TestCase):
    def setUp(self):
        self.fake = Faker("pl_PL")
        Faker.seed(0)

    def test_day(self):
        day = self.fake.day_of_week()
        assert day in PlProvider.DAY_NAMES.values()

    def test_month(self):
        month = self.fake.month_name()
        assert month in PlProvider.MONTH_NAMES.values()


class TestPtBr(unittest.TestCase):
    def setUp(self):
        self.fake = Faker("pt_BR")
        Faker.seed(0)

    def test_day(self):
        day = self.fake.day_of_week()
        assert day in PtBrProvider.DAY_NAMES.values()

    def test_month(self):
        month = self.fake.month_name()
        assert month in PtBrProvider.MONTH_NAMES.values()


class TestPtPt(unittest.TestCase):
    def setUp(self):
        self.fake = Faker("pt_PT")
        Faker.seed(0)

    def test_day(self):
        day = self.fake.day_of_week()
        assert day in PtPtProvider.DAY_NAMES.values()

    def test_month(self):
        month = self.fake.month_name()
        assert month in PtPtProvider.MONTH_NAMES.values()


class TestRoRo(unittest.TestCase):
    def setUp(self):
        self.fake = Faker("ro_RO")
        Faker.seed(0)

    def test_day(self):
        day = self.fake.day_of_week()
        assert day in RoRoProvider.DAY_NAMES.values()

    def test_month(self):
        month = self.fake.month_name()
        assert month in RoRoProvider.MONTH_NAMES.values()


class TestRuRu(unittest.TestCase):
    """Tests date_time in the ru_RU locale"""

    def setUp(self):
        self.fake = Faker("ru_RU")
        Faker.seed(0)

    def test_day(self):
        for _ in range(50):
            day = self.fake.day_of_week()
            assert isinstance(day, str)
            assert day in RuProvider.DAY_NAMES.values()

    def test_month(self):
        for _ in range(50):
            month = self.fake.month_name()
            assert isinstance(month, str)
            assert month in RuProvider.MONTH_NAMES.values()

    def test_timezone(self):
        for _ in range(100):
            timezone = self.fake.timezone()
            assert isinstance(timezone, str)
            assert re.match(r"[А-Яа-я]", timezone)


class TestSkSk(unittest.TestCase):
    def setUp(self):
        self.fake = Faker("sk_SK")
        Faker.seed(0)

    def test_day(self):
        day = self.fake.day_of_week()
        assert day in SkSkProvider.DAY_NAMES.values()

    def test_month(self):
        month = self.fake.month_name()
        assert month in SkSkProvider.MONTH_NAMES.values()


class TestSlSi(unittest.TestCase):
    def setUp(self):
        self.fake = Faker("sl_SI")
        Faker.seed(0)

    def test_day(self):
        day = self.fake.day_of_week()
        assert day in SlSiProvider.DAY_NAMES.values()

    def test_month(self):
        month = self.fake.month_name()
        assert month in SlSiProvider.MONTH_NAMES.values()


class TestTaIN(unittest.TestCase):
    """Tests date_time in the ta_IN locale"""

    def setUp(self):
        self.fake = Faker("ta_IN")
        Faker.seed(0)

    def test_day(self):
        day = self.fake.day_of_week()
        assert isinstance(day, str)
        assert day in TaInProvider.DAY_NAMES.values()

    def test_month(self):
        month = self.fake.month_name()
        assert isinstance(month, str)
        assert month in TaInProvider.MONTH_NAMES.values()


class TestThTh(unittest.TestCase):
    num_sample_runs = 50

    def setUp(self):
        self.fake = Faker("th_TH")
        Faker.seed(0)

    def test_day(self):
        day = self.fake.day_of_week()
        assert isinstance(day, str)
        assert day.startswith("วัน")

    def test_month(self):
        month = self.fake.month_name()
        assert isinstance(month, str)

    def test_date(self):
        # default format is "%-d %b %Y"
        # (date with no padding, abbreviated month, full year [4 digits])
        date = self.fake.date(thai_digit=True)
        for _ in range(self.num_sample_runs):
            assert re.fullmatch(
                r"[๐-๙]{1,2} "
                r"(ม\.ค\.|ก\.พ\.|มี\.ค\.|เม\.ย\.|พ\.ค\.|มิ\.ย\.|ก\.ค\.|ส\.ค\.|ก\.ย\.|ต\.ค\.|พ\.ย\.|ธ\.ค\.) "
                r"[๐-๙]{4}",
                date,
            )

    def test_time(self):
        time = self.fake.time(thai_digit=True)
        for _ in range(self.num_sample_runs):
            assert re.fullmatch(r"[๐-๙]{2}:[๐-๙]{2}:[๐-๙]{2}", time)

    def test_century(self):
        century = self.fake.century()
        assert isinstance(century, str)
        assert len(century) <= 2
        century = self.fake.century(thai_digit=True)
        for _ in range(self.num_sample_runs):
            assert re.fullmatch(r"[๑-๒]?[๐-๙]", century)

    def test_date_pattern(self):
        # unsupported or incomplete directive
        date = self.fake.date("%Q")
        assert date == "Q"
        date = self.fake.date("%%")
        assert date == "%"
        date = self.fake.date("%-")
        assert date == "-"
        date = self.fake.date("% ")
        assert date == " "
        date = self.fake.date("%0")
        assert date == "0"
        date = self.fake.date("%")
        assert date == "%"

        # may be not supported on Windows, try for coverage
        date = self.fake.date("%s")
        date = self.fake.date("%f")

        # National representation of the full weekday name
        date = self.fake.date("%A")
        assert isinstance(date, str)

        # National representation of the abbreviated weekday
        date = self.fake.date("%a")
        assert isinstance(date, str)
        assert len(date) <= 2

        # National representation of the full month name
        date = self.fake.date("%B")
        assert isinstance(date, str)
        assert "." not in date

        # National representation of the abbreviated month name
        date = self.fake.date("%b")
        assert isinstance(date, str)
        assert "." in date

        # Century as decimal number
        date = self.fake.date("%C")
        assert isinstance(date, str)

        # Locale’s appropriate date and time representation
        # พ   6 ต.ค. 01:40:00 2519  <-- left-aligned weekday, right-aligned day
        date = self.fake.date("%c")
        assert isinstance(date, str)

        # Equivalent to ``%m/%d/%y''
        date = self.fake.date("%D")
        assert isinstance(date, str)

        # Equivalent to ``%Y-%m-%d''
        date = self.fake.date("%F")
        assert isinstance(date, str)

        # ISO 8601 year with century representing the year that contains
        # the greater part of the ISO week (%V). Monday as the first day
        # of the week.
        date = self.fake.date("%G")
        assert isinstance(date, str)

        # Same year as in ``%G'',
        # but as a decimal number without century (00-99).
        date = self.fake.date("%g")
        assert isinstance(date, str)
        assert len(date) <= 2

        # BSD extension, ' 6-ต.ค.-2519'
        date = self.fake.date("%v")
        assert isinstance(date, str)

        # Locale’s appropriate time representation.
        date = self.fake.date("%X")
        assert isinstance(date, str)

        # Locale’s appropriate date representation.
        date = self.fake.date("%x")
        assert isinstance(date, str)

        # Year with century
        date = self.fake.date("%Y")
        assert isinstance(date, str)

        # Year without century
        date = self.fake.date("%y")
        assert isinstance(date, str)
        assert len(date) <= 2

        # National representation of the date and time
        # (the format is similar to that produced by date(1))
        # Wed  6 Oct 1976 01:40:00
        date = self.fake.date("%+")
        assert isinstance(date, str)

        # GNU libc extension,
        # no padding
        for _ in range(self.num_sample_runs):
            date = self.fake.date("%-d")
            assert isinstance(date, str)
            assert date[0] != "0"

        # GNU libc extension,
        # explicitly specify space (" ") for padding
        for _ in range(self.num_sample_runs):
            date = self.fake.date("%_d")
            assert isinstance(date, str)
            assert date[0] != "0"

        # GNU libc extension,
        # explicitly specify zero ("0") for padding
        for _ in range(self.num_sample_runs):
            date = self.fake.date("%0v")
            assert isinstance(date, str)
            assert date[0] != " "

        # GNU libc extension,
        # convert to upper case
        date = self.fake.date("%^p")
        assert isinstance(date, str)
        assert date.isupper()

        # GNU libc extension,
        # swap case - useful for %Z
        date = self.fake.date("%#p")
        assert isinstance(date, str)
        assert date.islower()

        # POSIX extension,
        # uses the locale's alternative representation
        # Not implemented yet
        # swap case - useful for %Z
        date = self.fake.date("%Ed")
        assert isinstance(date, str)

        # POSIX extension,
        # uses the locale's alternative numeric symbols
        date = self.fake.date("%Od")
        assert isinstance(date, str)
        assert date[0] not in "0123456789"


class TestTlPh(TestFilPh):
    def setup_faker(self):
        self.fake = Faker("tl_PH")
        Faker.seed(0)


class TestTrTr(unittest.TestCase):
    def setUp(self):
        self.fake = Faker("tr_TR")
        Faker.seed(0)

    def test_day(self):
        day = self.fake.day_of_week()
        assert day in TrTrProvider.DAY_NAMES.values()

    def test_month(self):
        month = self.fake.month_name()
        assert month in TrTrProvider.MONTH_NAMES.values()


class TestUzUz(unittest.TestCase):
    """Tests date_time in the uz_UZ locale"""

    def setUp(self):
        self.fake = Faker("uz_UZ")
        Faker.seed(0)

    def test_day(self):
        day = self.fake.day_of_week()
        assert isinstance(day, str)
        assert day in UzUzProvider.DAY_NAMES.values()

    def test_month(self):
        month = self.fake.month_name()
        assert isinstance(month, str)
        assert month in UzUzProvider.MONTH_NAMES.values()


class TestViVn(unittest.TestCase):
    """Tests date_time in the vi_VN locale"""

    def setUp(self):
        self.fake = Faker("vi_VN")
        Faker.seed(0)

    def test_day(self):
        day = self.fake.day_of_week()
        assert isinstance(day, str)
        assert day in ViVNProvider.DAY_NAMES.values()

    def test_month(self):
        month = self.fake.month_name()
        assert isinstance(month, str)
        assert month in ViVNProvider.MONTH_NAMES.values()


class TestZhCn(unittest.TestCase):
    def setUp(self):
        self.fake = Faker("zh-CN")
        Faker.seed(0)

    def test_day(self):
        day = self.fake.day_of_week()
        assert day in ZhCnProvider.DAY_NAMES.values()

    def test_month(self):
        month = self.fake.month_name()
        assert month in ZhCnProvider.MONTH_NAMES.values()


class TestZhTw(unittest.TestCase):
    def setUp(self):
        self.fake = Faker("zh-TW")
        Faker.seed(0)

    def test_day(self):
        day = self.fake.day_of_week()
        assert day in ZhTwProvider.DAY_NAMES.values()

    def test_month(self):
        month = self.fake.month_name()
        assert month in ZhTwProvider.MONTH_NAMES.values()

    def test_year(self):
        year = self.fake.year()
        assert isinstance(year, str)
        assert year.isdigit()
        assert len(year) >= 4

    def test_minguo_year(self):
        year = self.fake.minguo_year()
        assert isinstance(year, str)
        assert year.isdigit()
        assert 1 <= len(year) <= 3


class DatesOfBirth(unittest.TestCase):
    """
    Test Dates of Birth
    """

    def setUp(self):
        self.fake = Faker()
        Faker.seed(0)

    def test_date_of_birth(self):
        dob = self.fake.date_of_birth()
        assert isinstance(dob, date)

    @freezegun.freeze_time("2020-02-29")
    def test_date_of_birth_on_leap_day(self):
        """
        Freeze the date to a leap day to verify that the date_of_birth method  does not
        raise an error
        """
        dob = self.fake.date_of_birth()
        assert isinstance(dob, date)

    def test_value_errors(self):
        with self.assertRaises(ValueError):
            self.fake.date_of_birth(minimum_age=-1)

        with self.assertRaises(ValueError):
            self.fake.date_of_birth(maximum_age=-1)

        with self.assertRaises(ValueError):
            self.fake.date_of_birth(minimum_age=-2, maximum_age=-1)

        with self.assertRaises(ValueError):
            self.fake.date_of_birth(minimum_age=5, maximum_age=4)

    def test_type_errors(self):
        with self.assertRaises(TypeError):
            self.fake.date_of_birth(minimum_age=0.5)

        with self.assertRaises(TypeError):
            self.fake.date_of_birth(maximum_age="hello")

    def test_bad_age_range(self):
        with self.assertRaises(ValueError):
            self.fake.date_of_birth(minimum_age=5, maximum_age=0)

    def test_acceptable_age_range_five_years(self):
        for _ in range(100):
            now = datetime.now(utc).date()

            days_since_now = now - now
            days_since_six_years_ago = now - change_year(now, -6)

            dob = self.fake.date_of_birth(tzinfo=utc, minimum_age=0, maximum_age=5)
            days_since_dob = now - dob

            assert isinstance(dob, date)
            assert days_since_six_years_ago > days_since_dob >= days_since_now

    def test_acceptable_age_range_eighteen_years(self):
        for _ in range(100):
            now = datetime.now(utc).date()

            days_since_now = now - now
            days_since_nineteen_years_ago = now - change_year(now, -19)

            dob = self.fake.date_of_birth(tzinfo=utc, minimum_age=0, maximum_age=18)
            days_since_dob = now - dob

            assert isinstance(dob, date)
            assert days_since_nineteen_years_ago > days_since_dob >= days_since_now

    def test_identical_age_range(self):
        for _ in range(100):
            now = datetime.now(utc).date()

            days_since_five_years_ago = now - change_year(now, -5)
            days_since_six_years_ago = now - change_year(now, -6)

            dob = self.fake.date_of_birth(tzinfo=utc, minimum_age=5, maximum_age=5)
            days_since_dob = now - dob

            assert isinstance(dob, date)
            assert days_since_six_years_ago > days_since_dob >= days_since_five_years_ago

    def test_distant_age_range(self):
        for _ in range(100):
            now = datetime.now(utc).date()

            days_since_one_hundred_years_ago = now - change_year(now, -100)
            days_since_one_hundred_eleven_years_ago = now - change_year(now, -111)

            dob = self.fake.date_of_birth(minimum_age=100, maximum_age=110)
            days_since_dob = now - dob

            assert isinstance(dob, date)
            assert days_since_one_hundred_eleven_years_ago > days_since_dob >= days_since_one_hundred_years_ago


class TestMkMk(unittest.TestCase):
    """Tests date_time in the mk_MK locale"""

    def setUp(self):
        self.fake = Faker("mk_MK")
        Faker.seed(0)

    def test_day(self):
        for _ in range(50):
            day = self.fake.day_of_week()
            assert isinstance(day, str)
            assert day in MkMKProvider.DAY_NAMES.values()

    def test_month(self):
        for _ in range(50):
            month = self.fake.month_name()
            assert isinstance(month, str)
            assert month in MkMKProvider.MONTH_NAMES.values()
