---
paths:
  - "**/*.sql"
---

# SQL rules (load only when working on .sql files)

- Fully qualify every table: database.schema.table.
- Filter on a date range in every query against an event table.
- No `SELECT *` in anything that gets committed.
- Writes only to `SANDBOX_*` schemas.
