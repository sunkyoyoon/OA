from copy import deepcopy


class TicketService:
    VALID_PRIORITIES = {"low", "normal", "high"}

    def __init__(self):
        self._tickets = [
            {
                "id": 1,
                "title": "Email service is slow",
                "priority": "normal",
                "status": "open",
            },
            {
                "id": 2,
                "title": "VPN access request",
                "priority": "low",
                "status": "closed",
            },
        ]
        self._next_id = 3

    def list_tickets(self, status_filter=None):
        # Return copies so callers cannot mutate stored data.
        tickets = deepcopy(self._tickets)
        if status_filter:
            # TODO: status filtering should be applied here.
            pass
        return tickets

    def create_ticket(self, data):
        title = data.get("title", "").strip()
        if not title:
            return None, "Title is required"

        priority = data.get("priority", "normal")
        if priority not in self.VALID_PRIORITIES:
            # TODO: invalid priorities should be rejected.
            priority = "normal"

        ticket = {
            "id": self._next_id,
            "title": title,
            "priority": priority,
            "status": "open",
        }
        self._tickets.append(ticket)
        self._next_id += 1
        return deepcopy(ticket), None

    def close_ticket(self, ticket_id):
        for ticket in self._tickets:
            if ticket["id"] == int(ticket_id):
                updated = deepcopy(ticket)
                updated["status"] = "closed"
                # BUG: the updated copy is returned but never saved.
                return updated
        return None

    def update_ticket(self, ticket_id, data):
        for index, ticket in enumerate(self._tickets):
            if ticket["id"] == int(ticket_id):
                # BUG: missing fields are replaced with defaults.
                title = data.get("title", "").strip()
                priority = data.get("priority", "normal")

                if not title:
                    return None, "Title is required"
                if priority not in self.VALID_PRIORITIES:
                    return None, "Invalid priority"

                updated = {
                    "id": ticket["id"],
                    "title": title,
                    "priority": priority,
                    "status": ticket["status"],
                }
                self._tickets[index] = updated
                return deepcopy(updated), None
        return None, "not_found"
