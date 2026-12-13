# Multi-File Debugging Practice

A small simulated issue-tracker API for practising a repository-style coding assessment.
It uses only the Python standard library, so you do not need to install dependencies.

## Your task

You have inherited this application. Read the issue reports below, investigate the code,
fix the defects, and add tests where appropriate. Do not rewrite the application from scratch.

### Reported issues

**ISSUE-101 — Creating a ticket sometimes stores the wrong priority**
- `POST /tickets` accepts a title and priority.
- If priority is omitted, the documented default is `normal`.
- Valid priorities are `low`, `normal`, and `high`.
- The API should reject invalid priorities with HTTP 400.

**ISSUE-102 — Closing a ticket does not persist**
- `POST /tickets/{id}/close` should mark the ticket as closed.
- A successful response should contain the updated ticket.
- Closing an unknown ticket should return HTTP 404.

**ISSUE-103 — Ticket listing ignores the status filter**
- `GET /tickets?status=open` should return only open tickets.
- `GET /tickets?status=closed` should return only closed tickets.
- With no status filter, return all tickets.

**ISSUE-104 — Updating a ticket can erase its title**
- `PATCH /tickets/{id}` may update the title, priority, or both.
- Fields not included in the request must remain unchanged.
- Empty titles should be rejected with HTTP 400.

## Run it

From this folder:

```bash
python3 app.py
```

The server starts at `http://127.0.0.1:8000`.

In another terminal, run the tests:

```bash
python3 -m unittest discover -s tests -v
```

Some tests are expected to fail initially. Your goal is to make the test suite pass
and, ideally, add tests for edge cases you discover.

## Try the API

Create a ticket:

```bash
curl -X POST http://127.0.0.1:8000/tickets \
  -H "Content-Type: application/json" \
  -d '{"title":"Printer is offline","priority":"high"}'
```

List tickets:

```bash
curl http://127.0.0.1:8000/tickets
```

Filter tickets:

```bash
curl "http://127.0.0.1:8000/tickets?status=open"
```

Close ticket 1:

```bash
curl -X POST http://127.0.0.1:8000/tickets/1/close
```

Update ticket 1:

```bash
curl -X PATCH http://127.0.0.1:8000/tickets/1 \
  -H "Content-Type: application/json" \
  -d '{"priority":"low"}'
```

## Suggested assessment workflow

1. Read `README.md` and identify the expected behaviour.
2. Inspect the tests and project structure.
3. Trace each HTTP request through `app.py`, `routes.py`, and `ticket_service.py`.
4. Reproduce one issue at a time.
5. Make the smallest safe fix.
6. Run the full test suite after each change.
7. Explain the root cause and why your fix is correct.

The initial implementation intentionally contains defects. The test suite is not exhaustive.
