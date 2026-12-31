import unittest
from datetime import datetime, timezone
from flight_weeks import get_iso_week, sync_week_start


class FlightWeeks(unittest.TestCase):
    def test_utc_rollover(self):
        now = datetime(2027, 1, 1, tzinfo=timezone.utc)
        self.assertEqual(get_iso_week(now=now), '2026-W53')
        self.assertEqual(sync_week_start('53', now=now), datetime(2026, 12, 28, tzinfo=timezone.utc))
        self.assertEqual(get_iso_week('2027-01-04T00:30:00+02:00'), '2026-W53')
        self.assertEqual(get_iso_week('2027-01-04T00:00:00Z'), '2027-W01')
        self.assertEqual(sync_week_start('2026-W53', now=datetime(2027, 1, 4, tzinfo=timezone.utc)), datetime(2026, 12, 28, tzinfo=timezone.utc))
        with self.assertRaises(ValueError):
            sync_week_start('2027-W53', now=now)


if __name__ == '__main__':
    unittest.main()
