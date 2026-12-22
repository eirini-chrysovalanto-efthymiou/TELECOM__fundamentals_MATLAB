SELECT s.code,
       json_extract(a.value, '$.question') AS question,
       json_extract(a.value, '$.answer') AS answer,
       CASE json_extract(a.value, '$.correct')
         WHEN 1 THEN 'Σωστή' ELSE 'Λανθασμένη' END AS result
FROM submissions AS s, json_each(s.answers_json) AS a
ORDER BY s.code, CAST(a.key AS INTEGER);
