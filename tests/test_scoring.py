import unittest

from app.main import AppointmentFeatures, score_no_show_risk


class ScoringTests(unittest.TestCase):
    def test_high_risk_appointment(self):
        result = score_no_show_risk(
            AppointmentFeatures(
                age=42,
                days_until_appointment=21,
                previous_no_shows=2,
                reminder_sent=False,
                distance_miles=18.5,
            )
        )
        self.assertEqual(result.risk_band, "high")
        self.assertGreaterEqual(result.risk_score, 0.50)

    def test_low_risk_appointment(self):
        result = score_no_show_risk(
            AppointmentFeatures(
                age=55,
                days_until_appointment=2,
                previous_no_shows=0,
                reminder_sent=True,
                distance_miles=3,
            )
        )
        self.assertEqual(result.risk_band, "low")


if __name__ == "__main__":
    unittest.main()
