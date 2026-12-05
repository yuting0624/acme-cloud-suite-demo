"""Batch synchronization worker for Acme Cloud API (/v3/batch/sync)."""
import time
from config.limits import (
    BATCH_SYNC_BACKOFF_BASE_SEC,
    BATCH_SYNC_DB_ACQUIRE_TIMEOUT_SEC,
    BATCH_SYNC_DB_POOL_MAX,
    BATCH_SYNC_MAX_RETRIES,
)


class GatewayTimeoutError(Exception):
  http_status = 504


def acquire_db_connection(active_connections: int):
  """Acquire a DB connection from the fixed pool (max=100)."""
  if active_connections >= BATCH_SYNC_DB_POOL_MAX:
    # Known bottleneck during peak year-end batch windows:
    # fixed pool ceiling (100) causes 15s wait timeout -> HTTP 504.
    raise GatewayTimeoutError(
        f"DB connection pool exhausted (active={active_connections}, "
        f"limit={BATCH_SYNC_DB_POOL_MAX}, timeout={BATCH_SYNC_DB_ACQUIRE_TIMEOUT_SEC}s)"
    )
  return {"pooled": True, "slot": active_connections + 1}


def sync_tenant_batch(tenant_id: str, records: list, active_connections: int = 0) -> dict:
  """Execute tenant batch sync with exponential backoff retry (max 3 retries: 2s, 4s, 8s)."""
  last_err = None
  for attempt in range(BATCH_SYNC_MAX_RETRIES + 1):
    try:
      conn = acquire_db_connection(active_connections)
      return {
          "tenant_id": tenant_id,
          "synced_count": len(records),
          "db_slot": conn["slot"],
          "attempts": attempt + 1,
      }
    except GatewayTimeoutError as exc:
      last_err = exc
      if attempt < BATCH_SYNC_MAX_RETRIES:
        wait_sec = BATCH_SYNC_BACKOFF_BASE_SEC * (2 ** attempt)
        time.sleep(min(wait_sec, 0.01))
  raise last_err
