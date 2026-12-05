"""Synchronous audit log CSV export endpoint (/v3/audit-logs/export)."""
import csv
import io
from config.limits import CSV_EXPORT_MAX_ROWS, CSV_EXPORT_UTF8_BOM


class PayloadTooLargeError(Exception):
  http_status = 413


def export_audit_logs_csv(rows: list[dict]) -> bytes:
  """Export audit log rows to CSV.

  - Synchronous limit: 50,000 rows per request (`CSV_EXPORT_MAX_ROWS`).
  - Requests exceeding 50,000 rows raise HTTP 413 and recommend `/v3/audit-logs/export-async`.
  - Encodes with UTF-8 BOM (`utf-8-sig`) so Japanese text opens cleanly in Microsoft Excel.
  """
  if len(rows) > CSV_EXPORT_MAX_ROWS:
    raise PayloadTooLargeError(
        f"Requested {len(rows)} rows exceeds synchronous CSV limit ({CSV_EXPORT_MAX_ROWS}). "
        "Use async chunk export (/v3/audit-logs/export-async, up to 200,000 rows)."
    )
  buf = io.StringIO()
  fieldnames = ["timestamp", "actor", "action", "resource", "status"]
  writer = csv.DictWriter(buf, fieldnames=fieldnames)
  writer.writeheader()
  for row in rows:
    writer.writerow({k: row.get(k, "") for k in fieldnames})
  encoding = "utf-8-sig" if CSV_EXPORT_UTF8_BOM else "utf-8"
  return buf.getvalue().encode(encoding)
