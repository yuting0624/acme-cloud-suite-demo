"""Asynchronous chunked audit log export (/v3/audit-logs/export-async) for Enterprise tenants."""

ASYNC_EXPORT_MAX_ROWS = 200_000
ASYNC_CHUNK_SIZE = 25_000
SIGNED_URL_EXPIRY_HOURS = 24


def enqueue_async_export(tenant_id: str, total_rows: int, notify_email: str) -> dict:
  """Queue background CSV chunk export up to 200,000 rows and send signed download link via email."""
  if total_rows > ASYNC_EXPORT_MAX_ROWS:
    raise ValueError(f"Max async export rows is {ASYNC_EXPORT_MAX_ROWS}")
  chunks = (total_rows + ASYNC_CHUNK_SIZE - 1) // ASYNC_CHUNK_SIZE
  return {
      "tenant_id": tenant_id,
      "status": "QUEUED",
      "chunks": chunks,
      "notify_email": notify_email,
      "signed_url_expiry_hours": SIGNED_URL_EXPIRY_HOURS,
  }
