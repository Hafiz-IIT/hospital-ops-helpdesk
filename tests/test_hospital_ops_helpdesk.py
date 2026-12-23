import unittest

from hospital_ops_helpdesk import HelpRequest, route


class HospitalHelpdeskTests(unittest.TestCase):
    def test_appointment_routes_to_scheduling(self):
        result = route(HelpRequest("appointment", "reschedule"))
        self.assertEqual(result["route"], "scheduling")
        self.assertEqual(result["status"], "ROUTE")

    def test_records_need_reference(self):
        result = route(HelpRequest("records", "need a copy"))
        self.assertEqual(result["status"], "ASK")

    def test_emergency_detection_handles_case_punctuation_and_whitespace(self):
        result = route(HelpRequest("appointment", "PATIENT can't   breathe!!!"))
        self.assertEqual(result["status"], "ESCALATE")

    def test_category_is_normalized(self):
        result = route(HelpRequest(" Appointment ", "reschedule"))
        self.assertEqual(result["route"], "scheduling")

    def test_emergency_language_escalates(self):
        result = route(HelpRequest("appointment", "patient is unconscious"))
        self.assertEqual(result["status"], "ESCALATE")
        self.assertEqual(result["route"], "emergency")


if __name__ == "__main__":
    unittest.main()
