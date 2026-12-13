from urllib.parse import parse_qs

from ticket_service import TicketService

service = TicketService()


def handle_request(method, path, query_string, body):
    parts = [part for part in path.split("/") if part]
    query = parse_qs(query_string)

    if parts == ["tickets"] and method == "GET":
        status_filter = query.get("status", [None])[0]
        return 200, {"tickets": service.list_tickets(status_filter)}

    if parts == ["tickets"] and method == "POST":
        ticket, error = service.create_ticket(body)
        if error:
            return 400, {"error": error}
        return 201, {"ticket": ticket}

    if len(parts) == 2 and parts[0] == "tickets" and method == "PATCH":
        ticket_id = parts[1]
        ticket, error = service.update_ticket(ticket_id, body)
        if error == "not_found":
            return 404, {"error": "Ticket not found"}
        if error:
            return 400, {"error": error}
        return 200, {"ticket": ticket}

    if len(parts) == 3 and parts[0] == "tickets" and parts[2] == "close" and method == "POST":
        ticket = service.close_ticket(parts[1])
        if ticket is None:
            return 404, {"error": "Ticket not found"}
        return 200, {"ticket": ticket}

    return 404, {"error": "Route not found"}
