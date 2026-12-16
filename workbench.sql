-- Tell a line code from a partial match
-- Run each statement separately in a fresh development database.

CREATE TABLE unishop.signs (id TEXT PRIMARY KEY, body TEXT, route TEXT);

INSERT INTO unishop.signs VALUES ('A', 'line 1', '1'), ('B', 'line 10', '10'), ('C', 'platform 1', '3');

SELECT id, body
FROM unishop.signs
WHERE body LIKE '%1%'
ORDER BY id;

SELECT id, body
FROM unishop.signs
WHERE route = '1';
