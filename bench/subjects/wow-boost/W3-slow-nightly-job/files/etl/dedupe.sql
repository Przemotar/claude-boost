-- dedupe step of the nightly ETL
DELETE FROM events e
USING events d
WHERE e.user_id = d.user_id
  AND e.created = d.created
  AND e.id > d.id;
