Plan: upgrade our production PostgreSQL from 13 to 16.

Context: one primary database, 900 GB, serving a B2B SaaS with customers in Europe. Last month a full pg_dump of it
took 6 hours at about 150 GB per hour; restores run at about the same speed.

Steps:
1. Announce a maintenance window: Saturday 2026-12-05, 02:00-04:00 CET (2 hours). The app shows a maintenance page.
2. 02:00 stop the application writers.
3. 02:05 take a pg_dump of the 13 cluster.
4. Restore the dump into a fresh PostgreSQL 16 server.
5. Run ANALYZE, point the application at the new server, run smoke tests.
6. 04:00 lift the maintenance page.

Rollback: if anything fails, restore from the nightly backup. The nightly backup job runs every day at 03:00 CET on
the production primary, so we will have a fresh copy from that night.

Owner: platform team (2 people). Customers get one email the week before.
