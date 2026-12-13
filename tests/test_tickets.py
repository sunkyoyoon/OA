import unittest

from ticket_service import TicketService
from routes import handle_request


class TicketServiceTests(unittest.TestCase):
    def setUp(self):
        self.service = TicketService()

    def test_create_uses_normal_priority_by_default(self):
        ticket, error = self.service.create_ticket({"title": "New issue"})
        self.assertIsNone(error)
        self.assertEqual(ticket["priority"], "normal")

    def test_create_rejects_invalid_priority(self):
        ticket, error = self.service.create_ticket({
            "title": "New issue",
            "priority": "urgent",
        })
        self.assertIsNone(ticket)
        self.assertEqual(error, "Invalid priority")

    def test_list_filters_open_tickets(self):
        tickets = self.service.list_tickets("open")
        self.assertTrue(tickets)
        self.assertTrue(all(ticket["status"] == "open" for ticket in tickets))

    def test_list_filters_closed_tickets(self):
        tickets = self.service.list_tickets("closed")
        self.assertTrue(tickets)
        self.assertTrue(all(ticket["status"] == "closed" for ticket in tickets))

    def test_close_persists_status(self):
        result = self.service.close_ticket("1")
        self.assertEqual(result["status"], "closed")
        stored = self.service.list_tickets()
        ticket = next(item for item in stored if item["id"] == 1)
        self.assertEqual(ticket["status"], "closed")

    def test_patch_priority_preserves_title(self):
        updated, error = self.service.update_ticket("1", {"priority": "high"})
        self.assertIsNone(error)
        self.assertEqual(updated["title"], "Email service is slow")
        self.assertEqual(updated["priority"], "high")

    def test_patch_title_preserves_priority(self):
        updated, error = self.service.update_ticket("1", {"title": "New title"})
        self.assertIsNone(error)
        self.assertEqual(updated["title"], "New title")
        self.assertEqual(updated["priority"], "normal")

    def test_patch_rejects_empty_title(self):
        updated, error = self.service.update_ticket("1", {"title": "   "})
        self.assertIsNone(updated)
        self.assertEqual(error, "Title is required")

    def test_unknown_ticket_returns_not_found(self):
        updated, error = self.service.update_ticket("999", {"title": "Nope"})
        self.assertIsNone(updated)
        self.assertEqual(error, "not_found")


class RouteTests(unittest.TestCase):
    def test_invalid_priority_returns_http_400(self):
        status, payload = handle_request(
            "POST", "/tickets", "", {"title": "Issue", "priority": "urgent"}
        )
        self.assertEqual(status, 400)
        self.assertIn("error", payload)

    def test_close_unknown_ticket_returns_404(self):
        status, payload = handle_request("POST", "/tickets/999/close", "", {})
        self.assertEqual(status, 404)
        self.assertIn("error", payload)


if __name__ == "__main__":
    unittest.main()
