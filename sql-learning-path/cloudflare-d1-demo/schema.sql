-- 1. Πίνακας συμμετεχόντων.
-- IF NOT EXISTS: δεν διαγράφει ούτε αντικαθιστά υπάρχοντα πίνακα.
CREATE TABLE IF NOT EXISTS participants (
  -- Ο κωδικός είναι μοναδικός και υποχρεωτικός, μήκους 6 έως 32 χαρακτήρων.
  code TEXT PRIMARY KEY NOT NULL CHECK (length(code) BETWEEN 6 AND 32)
);

-- 2. Πίνακας υποβολών: μία γραμμή για κάθε ολοκληρωμένο κουίζ.
CREATE TABLE IF NOT EXISTS submissions (
  id INTEGER PRIMARY KEY, -- Μοναδικός αριθμός εγγραφής, δημιουργείται αυτόματα.
  -- Ο κωδικός είναι μοναδικός ανά υποβολή και συνδέεται με τον πίνακα participants.
  code TEXT NOT NULL UNIQUE REFERENCES participants(code),
  answers_json TEXT NOT NULL, -- Οι ερωτήσεις και απαντήσεις αποθηκεύονται σε JSON.
  score INTEGER NOT NULL CHECK (score >= 0), -- Πλήθος σωστών απαντήσεων.
  -- Συνολικές ερωτήσεις: θετικός αριθμός, με τη βαθμολογία να μην τον υπερβαίνει.
  total INTEGER NOT NULL CHECK (total > 0 AND score <= total),
  submitted_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP -- Ημερομηνία/ώρα (UTC).
);

-- 3. Δύο φανταστικοί κωδικοί για τη δοκιμή του demo.
-- OR IGNORE: δεν προκαλεί διπλή εγγραφή αν το schema εκτελεστεί ξανά.
INSERT OR IGNORE INTO participants (code) VALUES ('DEMO001'), ('DEMO002');
