# Business API guide

The Wayra Business API lets Business plan customers create shipments and track them from their
own systems.

## Environments

- **Sandbox**: `https://sandbox.api.wayra.example/v2`. Shipments created here are never picked up.
- **Production**: `https://api.wayra.example/v2`.

## Authentication

Every request must include an API key in the `X-Wayra-Key` header. Keys are created by the
account owner in the dashboard and can be revoked at any time. A key that has not been used for
90 days is disabled automatically.

## Rate limits

Each key can make up to 120 requests per minute. Requests over the limit receive a `429`
response with a `Retry-After` header.

## Webhooks

Wayra sends a webhook when a shipment changes status. If your endpoint does not answer with a
`2xx` status within 10 seconds, Wayra retries up to 5 times with exponential backoff. After the
fifth failed retry the event is dropped.
