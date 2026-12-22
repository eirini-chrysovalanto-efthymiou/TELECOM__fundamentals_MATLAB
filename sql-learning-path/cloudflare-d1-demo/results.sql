-- Προβολή συνολικής βαθμολογίας και ώρας υποβολής.
SELECT code,        -- Κωδικός συμμετοχής.
       score,       -- Αριθμός σωστών απαντήσεων.
       total,       -- Αριθμός ερωτήσεων του κουίζ.
       submitted_at -- Χρόνος καταχώρισης σε UTC.
FROM submissions    -- Πίνακας από τον οποίο διαβάζονται οι εγγραφές.
ORDER BY submitted_at; -- Ταξινόμηση από την παλαιότερη υποβολή.
-- Αναλυτική προβολή: μία γραμμή για κάθε απάντηση κάθε συμμετέχοντα.
SELECT s.code, -- Κωδικός της υποβολής (s είναι συντομογραφία του submissions).
       json_extract(a.value, '$.question') AS question, -- Κείμενο ερώτησης από το JSON.
       json_extract(a.value, '$.answer') AS answer, -- Επιλογή που υποβλήθηκε.
       CASE json_extract(a.value, '$.correct') -- Η τιμή correct είναι 1 ή 0.
         WHEN 1 THEN 'Σωστή' ELSE 'Λανθασμένη' END AS result
FROM submissions AS s,
     json_each(s.answers_json) AS a -- Μετατρέπει κάθε στοιχείο του JSON σε γραμμή.
ORDER BY s.code, CAST(a.key AS INTEGER); -- Κατά κωδικό, έπειτα κατά σειρά ερώτησης.
