"""Runtime limits and retry settings for Acme Cloud Suite v3.2."""

# Audit log synchronous CSV export limits
CSV_EXPORT_MAX_ROWS = 50_000
CSV_EXPORT_TIMEOUT_SEC = 45
CSV_EXPORT_UTF8_BOM = True  # Prevent garbled Japanese characters in Excel

# Batch sync DB connection pool & retry settings
# NOTE: Peak year-end traffic can saturate pool=100 and trigger HTTP 504.
BATCH_SYNC_DB_POOL_MAX = 100
BATCH_SYNC_DB_ACQUIRE_TIMEOUT_SEC = 15
BATCH_SYNC_MAX_RETRIES = 3
BATCH_SYNC_BACKOFF_BASE_SEC = 2.0  # Exponential backoff: 2s -> 4s -> 8s

# Webhook & API defaults
WEBHOOK_MAX_PAYLOAD_KB = 512
