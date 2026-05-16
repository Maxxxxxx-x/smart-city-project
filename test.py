import unittest
from report import Report

class TestReport(unittest.TestCase):

    def setUp(self):  # <--- Note the capital 'U'
        """Set up dummy data to use across test cases."""
        self.dummy_image = b"fake_jpeg_binary_bytes_data_12345"
        self.valid_report = Report(
            client_id="sensor_01",
            coordinate=(-122.4194, 37.7749),
            description="Motion detected in North Sector.",
            image=self.dummy_image
        )

    def test_serialization_and_deserialization(self):
        """Verify that an object can convert to JSON and back without losing data."""
        # Step 1: Convert to JSON string
        json_payload = self.valid_report.to_json()
        self.assertIsInstance(json_payload, str)

        # Step 2: Reconstruct from JSON string
        reconstructed_report = Report.from_json(json_payload)

        # Step 3: Assert values match perfectly
        self.assertEqual(reconstructed_report.client_id, self.valid_report.client_id)
        self.assertEqual(reconstructed_report.coordinate, self.valid_report.coordinate)
        self.assertEqual(reconstructed_report.description, self.valid_report.description)
        self.assertEqual(reconstructed_report.image, self.valid_report.image)

    def test_invalid_coordinates(self):
        """Verify that bad coordinate dimensions raise a ValueError."""
        # Too many elements
        with self.assertRaises(ValueError):
            Report("id1", (1.0, 2.0, 3.0), "Test", self.dummy_image)

        # Too few elements
        with self.assertRaises(ValueError):
            Report("id2", (1.0,), "Test", self.dummy_image)

        # Wrong type entirely
        with self.assertRaises(ValueError):
            Report("id3", "not-a-coordinate", "Test", self.dummy_image)

    def test_string_representation(self):
        """Ensure the __str__ method formats output beautifully."""
        report_str = str(self.valid_report)
        self.assertIn("Client Id: sensor_01", report_str)
        self.assertIn("Coordinates: (-122.4194, 37.7749)", report_str)
        self.assertIn("Image Size: 33 bytes", report_str)

if __name__ == "__main__":
    unittest.main()
