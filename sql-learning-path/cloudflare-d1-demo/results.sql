-- Ερωτήματα για εκτέλεση στο ιδιωτικό D1 Console του project.
-- Συνολική βαθμολογία και χρόνος υποβολής ανά κωδικό.
SELECT code, score, total, submitted_at
FROM submissions
ORDER BY submitted_at;

-- Μία γραμμή ανά απάντηση και ανά κωδικό.
SELECT s.code,
       json_extract(a.value, '$.question') AS question,
       json_extract(a.value, '$.answer') AS answer,
       CASE json_extract(a.value, '$.correct')
         WHEN 1 THEN 'Σωστή' ELSE 'Λανθασμένη' END AS result
FROM submissions AS s, json_each(s.answers_json) AS a
ORDER BY s.code, CAST(a.key AS INTEGER);
