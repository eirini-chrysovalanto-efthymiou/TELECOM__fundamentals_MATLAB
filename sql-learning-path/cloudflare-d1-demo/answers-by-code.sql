-- Προβολή μόνο των απαντήσεων ενός δοκιμαστικού κωδικού.
SELECT s.code, -- Κωδικός συμμετοχής.
       json_extract(a.value, '$.question') AS question, -- Ερώτηση.
       json_extract(a.value, '$.answer') AS answer, -- Επιλογή.
       CASE json_extract(a.value, '$.correct')
         WHEN 1 THEN 'Σωστή' ELSE 'Λανθασμένη' END AS result
FROM submissions AS s,
     json_each(s.answers_json) AS a -- Μία γραμμή ανά απάντηση.
WHERE s.code = 'SAMPLE01' -- Αλλάζω μόνο την τιμή SAMPLE01, διατηρώ τα εισαγωγικά.
ORDER BY CAST(a.key AS INTEGER); -- Οι ερωτήσεις στη σειρά.
