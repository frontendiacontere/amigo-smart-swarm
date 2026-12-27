---
name: fastapi
description: How AmigoSmart writes its Python API in apps/api. Use when planning, writing or reviewing an endpoint, a business rule, an error or an API test.
---

# The API in AmigoSmart

The reasons are in ADR-0003, ADR-0004 and API-0001 to 0004.

## A module

`apps/api/src/amigo_api/modules/<name>/`

| File | Holds | Never |
| --- | --- | --- |
| `router.py` | HTTP: path, status, response type | a rule or a query |
| `schemas.py` | what goes in and out | database types |
| `service.py` | the rules, as plain typed functions | HTTP objects |
| `repository.py` | the queries | a decision |

Another module is reached through its `service.py`. Only `travel` calls the map provider, and only
`notifications` calls a message provider.

## An endpoint

- Give it a response type, its errors and a stable `operation_id`. The front-end client is generated
  from them, so regenerate and commit `libs/api-client` in the same change.
- Input models refuse unknown fields. A value that may be unknown is `| None`, never `0` or `""`.
- It gets the business and the open transaction from the shared dependency, and has no other way to
  reach the database. The business never comes from the body or the query.
- It needs sign-in unless it is on the public list.
- Never call an outside service while a transaction is open: read, call, then check again and save.
- A create takes an `Idempotency-Key`. A status change names the status it expects.

## Errors

One shape, with a code the apps translate. Validation errors must not repeat what was sent, because
it can be someone's address.

```python
from uuid import uuid4

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from pydantic import BaseModel, ConfigDict


class ApiError(Exception):
    def __init__(self, status: int, code: str) -> None:
        self.status = status
        self.code = code


def problem(status: int, code: str, **extra: object) -> JSONResponse:
    body = {"type": "about:blank", "status": status, "code": code, "reference": str(uuid4()), **extra}
    return JSONResponse(body, status_code=status, media_type="application/problem+json")


class Input(BaseModel):
    model_config = ConfigDict(extra="forbid")


app = FastAPI()


@app.exception_handler(ApiError)
async def on_api_error(_: Request, error: ApiError) -> JSONResponse:
    return problem(error.status, error.code)


@app.exception_handler(RequestValidationError)
async def on_invalid_input(_: Request, error: RequestValidationError) -> JSONResponse:
    fields = [{"field": ".".join(map(str, e["loc"])), "code": e["type"]} for e in error.errors()]
    return problem(422, "invalid_input", fields=fields)
```

Log the same reference. Another business's record is `404`, never `403`.

## Time

Refuse a time without a zone (`AwareDatetime`). Store UTC. Work out days and opening hours with
`zoneinfo` in the business's zone. Take the current time from the one clock, never `datetime.now()`
in a rule.

## Tests

pytest, against a real Postgres, never SQLite: the access rules and the overlap constraint live there.
For every endpoint: it works, bad input, no sign-in, **the wrong business**, and a repeated request. Fake
outside services at their interface, in their real response shape.
