// Αλλάξτε τις ερωτήσεις, τις επιλογές και τον δείκτη σωστής απάντησης.
// correct: 0 = πρώτη επιλογή, 1 = δεύτερη, κ.ο.κ.
const QUIZ_TITLE = "Συμβολή του φωτός";
const QUESTIONS = [
  { text: "Πότε έχουμε ενισχυτική συμβολή δύο σύμφωνων κυμάτων;",
    options: ["Όταν έχουν ίδια φάση", "Όταν έχουν αντίθετη φάση", "Πάντα"], correct: 0 },
  { text: "Ποια διαφορά φάσης δίνει πλήρη ακύρωση για ίσα πλάτη;",
    options: ["90°", "180°", "360°"], correct: 1 },
  { text: "Ποια διαφορά δρόμου αντιστοιχεί σε αντίθετη φάση για πηγές ίδιας φάσης;",
    options: ["λ", "2λ", "λ/2"], correct: 2 }
];

const esc = value => String(value).replace(/[&<>"']/g, c =>
  ({ "&":"&amp;", "<":"&lt;", ">":"&gt;", '"':"&quot;", "'":"&#39;" }[c]));

const headers = {
  "content-type": "text/html; charset=utf-8",
  "cache-control": "no-store",
  "x-content-type-options": "nosniff",
  "referrer-policy": "no-referrer",
  "content-security-policy": "default-src 'none'; style-src 'unsafe-inline'; form-action 'self'; base-uri 'none'; frame-ancestors 'none'"
};

function page(body, status = 200) {
  return new Response(`<!doctype html><html lang="el"><meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>${esc(QUIZ_TITLE)}</title><style>
  body{font:17px/1.6 system-ui,sans-serif;background:#f7f7f7;color:#232323;margin:0}
  main{max-width:680px;margin:2rem auto;padding:1.3rem;background:white;border:1px solid #ddd;border-radius:8px}
  h1{font-size:1.6rem}fieldset{border:1px solid #ccc;padding:1rem;margin:1.2rem 0}
  label{display:block;padding:.35rem 0}input[type=text]{font:inherit;padding:.45rem;max-width:100%;box-sizing:border-box}
  input[type=radio]{margin-right:.5rem}button{font:inherit;background:#184e77;color:white;border:0;border-radius:4px;padding:.7rem 1.2rem}
  a{color:#184e77}small{display:block;color:#444}@media(max-width:720px){main{margin:.5rem;padding:1rem}}
  </style><main><h1>${esc(QUIZ_TITLE)}</h1>${body}</main></html>`, {status, headers});
}
function form() {
  const fields = QUESTIONS.map((q,i) => `<fieldset><legend>${i+1}. ${esc(q.text)}</legend>${
    q.options.map((o,j) => `<label><input type="radio" name="q${i}" value="${j}" required>${esc(o)}</label>`).join("")
  }</fieldset>`).join("");
  return page(`<p>Επιλέξτε μία απάντηση για κάθε ερώτηση. Χρησιμοποιήστε μόνο τον κωδικό που σας έδωσε ο εκπαιδευτικός.</p>
    <form method="post" action="/submit">
    <label for="code">Κωδικός συμμετοχής</label>
    <input id="code" name="code" type="text" required maxlength="32" pattern="[A-Za-z0-9_-]{6,32}" autocomplete="off" spellcheck="false">
    <small>Μη γράφετε όνομα, email ή προσωπικά στοιχεία. Μία υποβολή ανά κωδικό.</small>
    ${fields}<button type="submit">Υποβολή</button></form>`);
}
const back = '<p><a href="/">Επιστροφή στις ερωτήσεις</a></p>';

export default {
  async fetch(request, env) {
    const url = new URL(request.url);
    if (url.pathname === "/" && request.method === "GET") return form();
    if (url.pathname !== "/submit" || request.method !== "POST") return page("<p>Η σελίδα δεν βρέθηκε.</p>", 404);
    if (!env.DB) return page("<p>Δεν έχει συνδεθεί ακόμη η βάση D1. Ενημερώστε τον εκπαιδευτικό.</p>", 503);
    if (request.headers.get("origin") && request.headers.get("origin") !== url.origin)
      return page("<p>Μη έγκυρη προέλευση υποβολής.</p>", 403);
    if (!(request.headers.get("content-type") || "").startsWith("application/x-www-form-urlencoded"))
      return page("<p>Μη έγκυρη μορφή υποβολής.</p>", 400);
    if (Number(request.headers.get("content-length") || 0) > 8192) return page("<p>Η υποβολή είναι πολύ μεγάλη.</p>", 413);
    try {
      const raw = await request.text();
      if (raw.length > 8192) return page("<p>Η υποβολή είναι πολύ μεγάλη.</p>", 413);
      const data = new URLSearchParams(raw);
      const code = (data.get("code") || "").trim();
      if (!/^[A-Za-z0-9_-]{6,32}$/.test(code)) return page("<p>Ελέγξτε τον κωδικό συμμετοχής.</p>"+back, 400);
      const answers = [];
      let score = 0;
      for (let i=0;i<QUESTIONS.length;i++) {
        const q=QUESTIONS[i], answer=data.get("q"+i);
        if (answer===null || !/^\d+$/.test(answer) || Number(answer)>=q.options.length)
          return page("<p>Απαντήστε σε όλες τις ερωτήσεις.</p>"+back, 400);
        const choice=Number(answer), correct=choice===q.correct;
        score += Number(correct);
        answers.push({question:q.text,answer:q.options[choice],correct});
      }
      const participant=await env.DB.prepare("SELECT code FROM participants WHERE code = ?").bind(code).first();
      if (!participant) return page("<p>Ο κωδικός δεν αναγνωρίζεται.</p>"+back, 400);
      // Μία καταχώριση ανά κωδικό. Η βαθμολογία υπολογίζεται στον Worker, όχι στο browser.
      const result=await env.DB.prepare(
        "INSERT INTO submissions (code, answers_json, score, total) VALUES (?, ?, ?, ?) ON CONFLICT(code) DO NOTHING"
      ).bind(code, JSON.stringify(answers), score, QUESTIONS.length).run();
      if (!result.success) throw new Error("D1 write failed");
      if (result.meta.changes===0) return page("<p>Έχει ήδη υποβληθεί απάντηση με αυτόν τον κωδικό.</p>",409);
      return page(`<p>Οι απαντήσεις σας αποθηκεύτηκαν.</p><p>Βαθμολογία: <strong>${score} / ${QUESTIONS.length}</strong></p>`,201);
    } catch (error) {
      // Δεν επιστρέφουμε πληροφορίες ή δεδομένα της βάσης στους επισκέπτες.
      console.error("Quiz submission failed:", error?.message);
      return page("<p>Η υποβολή δεν αποθηκεύτηκε. Δοκιμάστε ξανά ή ενημερώστε τον εκπαιδευτικό.</p>"+back,503);
    }
  }
};
