-- 0042_drop_unused_indexes.sql
-- Drop indexes with low usage according to pg_stat_user_indexes (last 7 days).
DROP INDEX IF EXISTS idx_events_session;
DROP INDEX IF EXISTS idx_events_user_created;
