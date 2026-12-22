-- Εκτελέστε μία φορά στο D1 Console.
CREATE TABLE IF NOT EXISTS participants (
  code TEXT PRIMARY KEY NOT NULL CHECK (length(code) BETWEEN 6 AND 32)
);
CREATE TABLE IF NOT EXISTS submissions (
  id INTEGER PRIMARY KEY,
  code TEXT NOT NULL UNIQUE REFERENCES participants(code),
  answers_json TEXT NOT NULL,
  score INTEGER NOT NULL CHECK (score >= 0),
  total INTEGER NOT NULL CHECK (total > 0 AND score <= total),
  submitted_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
);
-- Μόνο για το δοκιμαστικό demo. Πριν από πραγματική χρήση, δημιουργήστε
-- δικούς σας μοναδικούς, μη προβλέψιμους κωδικούς και αφαιρέστε τους δοκιμαστικούς.
INSERT OR IGNORE INTO participants (code) VALUES ('DEMO001'), ('DEMO002');
