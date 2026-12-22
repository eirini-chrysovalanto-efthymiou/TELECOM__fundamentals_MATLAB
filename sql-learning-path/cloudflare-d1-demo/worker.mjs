// ==================== ΕΡΩΤΗΣΕΙΣ ΚΟΥΙΖ ====================
// Ο τίτλος που εμφανίζεται στη σελίδα και στην καρτέλα του browser.
const QUIZ_TITLE = "Συμβολή του φωτός";

// Κάθε ερώτηση έχει κείμενο, επιλογές και τη θέση της σωστής απάντησης.
// Η αρίθμηση correct ξεκινά από 0: 0 = πρώτη επιλογή, 1 = δεύτερη, 2 = τρίτη.
const QUESTIONS = [
  {
    text: "Πότε έχουμε ενισχυτική συμβολή δύο σύμφωνων κυμάτων;",
    options: ["Όταν έχουν ίδια φάση", "Όταν έχουν αντίθετη φάση", "Πάντα"],
    correct: 0
  },
  {
    text: "Ποια διαφορά φάσης δίνει πλήρη ακύρωση για ίσα πλάτη;",
    options: ["90°", "180°", "360°"],
    correct: 1
  },
  {
    text: "Ποια διαφορά δρόμου αντιστοιχεί σε αντίθετη φάση για πηγές ίδιας φάσης;",
    options: ["λ", "2λ", "λ/2"],
    correct: 2
  }
];

// ==================== HTML ΚΑΙ ΕΜΦΑΝΙΣΗ ====================
// Μετατρέπει τους ειδικούς χαρακτήρες σε ασφαλές κείμενο HTML.
const esc = value => String(value).replace(/[&<>"']/g, c =>
  ({ "&":"&amp;", "<":"&lt;", ">":"&gt;", '"':"&quot;", "'":"&#39;" }[c]));

// Οι κεφαλίδες συνοδεύουν κάθε HTTP απάντηση του Worker.
const headers = {
  "content-type": "text/html; charset=utf-8", // Η σελίδα είναι HTML με ελληνικούς χαρακτήρες.
  "cache-control": "no-store",               // Η απάντηση δεν αποθηκεύεται προσωρινά.
  "x-content-type-options": "nosniff",       // Ο browser σέβεται τον δηλωμένο τύπο αρχείου.
  "referrer-policy": "no-referrer",           // Δεν μεταδίδεται η διεύθυνση προέλευσης.
  // Επιτρέπεται η τοπική φόρμα και το ενσωματωμένο CSS, όχι εξωτερικά scripts.
  "content-security-policy": "default-src 'none'; style-src 'unsafe-inline'; form-action 'self'; base-uri 'none'; frame-ancestors 'none'"
};

// Κοινό πρότυπο σελίδας: δέχεται το περιεχόμενο και τον HTTP κωδικό κατάστασης.
function page(body, status = 200) {
  // Response επιστρέφει το τελικό HTML στον browser. Το CSS βρίσκεται στο <style>.
  return new Response(`<!doctype html>
<html lang="el">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>${esc(QUIZ_TITLE)}</title>
  <style>
    /* Γραμματοσειρά, χρώμα κειμένου και φόντο. */
    body{font:17px/1.6 system-ui,sans-serif;background:#f7f7f7;color:#232323;margin:0}
    /* Κεντρικό πλαίσιο περιεχομένου. */
    main{max-width:680px;margin:2rem auto;padding:1.3rem;background:white;border:1px solid #ddd;border-radius:8px}
    /* Μέγεθος του τίτλου. */
    h1{font-size:1.6rem}
    /* Πλαίσιο γύρω από κάθε ομάδα απαντήσεων. */
    fieldset{border:1px solid #ccc;padding:1rem;margin:1.2rem 0}
    /* Κάθε επιλογή και ετικέτα σε χωριστή γραμμή. */
    label{display:block;padding:.35rem 0}
    /* Εμφάνιση του πεδίου κωδικού συμμετοχής. */
    input[type=text]{font:inherit;padding:.45rem;max-width:100%;box-sizing:border-box}
    /* Μικρό κενό δίπλα στο κουμπί επιλογής. */
    input[type=radio]{margin-right:.5rem}
    /* Εμφάνιση του κουμπιού υποβολής. */
    button{font:inherit;background:#184e77;color:white;border:0;border-radius:4px;padding:.7rem 1.2rem}
    /* Χρώμα συνδέσμων και βοηθητικών πληροφοριών. */
    a{color:#184e77}
    small{display:block;color:#444}
    /* Λιγότερα περιθώρια σε μικρές οθόνες. */
    @media(max-width:720px){main{margin:.5rem;padding:1rem}}
  </style>
</head>
<body>
  <!-- Ο τίτλος και το περιεχόμενο κάθε διαφορετικής σελίδας. -->
  <main><h1>${esc(QUIZ_TITLE)}</h1>${body}</main>
</body>
</html>`, {status, headers});
}

// Δημιουργία της φόρμας από τον πίνακα QUESTIONS.
function form() {
  // map: για κάθε ερώτηση δημιουργεί μία ομάδα επιλογών.
  const fields = QUESTIONS.map((q, i) => {
    // Κάθε επιλογή έχει κοινό όνομα q0, q1 κ.λπ. και μοναδική αριθμητική τιμή j.
    const options = q.options.map((o, j) =>
      `<label><input type="radio" name="q${i}" value="${j}" required>${esc(o)}</label>`
    ).join(""); // Ενώνει τις επιλογές σε ένα κείμενο HTML.

    // legend: αριθμός και κείμενο ερώτησης, μέσα σε fieldset.
    return `<fieldset><legend>${i+1}. ${esc(q.text)}</legend>${options}</fieldset>`;
  }).join(""); // Ενώνει όλες τις ερωτήσεις στη φόρμα.

  // POST: η φόρμα στέλνει τις απαντήσεις στο /submit του ίδιου Worker.
  return page(`<p>Επιλέξτε μία απάντηση για κάθε ερώτηση. Χρησιμοποιήστε μόνο τον κωδικό που σας έδωσε ο εκπαιδευτικός.</p>
    <form method="post" action="/submit">
      <!-- Πεδίο για έναν κωδικό 6–32 χαρακτήρων, όχι όνομα ή email. -->
      <label for="code">Κωδικός συμμετοχής</label>
      <input id="code" name="code" type="text" required minlength="6" maxlength="32" pattern="[A-Za-z0-9_\\-]{6,32}" autocomplete="off" spellcheck="false">
      <small>Μη γράφετε όνομα, email ή προσωπικά στοιχεία. Μία υποβολή ανά κωδικό.</small>
      <!-- Εμφανίζονται οι ερωτήσεις που δημιουργήθηκαν παραπάνω. -->
      ${fields}
      <button type="submit">Υποβολή</button>
    </form>`);
}

// Κοινός σύνδεσμος επιστροφής για λανθασμένη ή ελλιπή υποβολή.
const back = '<p><a href="/">Επιστροφή στις ερωτήσεις</a></p>';

// ==================== ΛΕΙΤΟΥΡΓΙΑ WORKER ====================
// Το Cloudflare καλεί τη fetch για κάθε εισερχόμενο αίτημα HTTP.
export default {
  async fetch(request, env) {
    // Διαχωρίζει τη διεύθυνση σε διαδρομή (pathname), προέλευση κ.λπ.
    const url = new URL(request.url);

    // GET /: εμφάνιση του κουίζ χωρίς εγγραφή στη βάση.
    if (url.pathname === "/" && request.method === "GET") return form();

    // Ο Worker δέχεται υποβολές μόνο στη διαδρομή POST /submit.
    if (url.pathname !== "/submit" || request.method !== "POST")
      return page("<p>Η σελίδα δεν βρέθηκε.</p>", 404);

    // env.DB: η σύνδεση (binding) που ορίζεται στο Dashboard.
    if (!env.DB)
      return page("<p>Δεν έχει συνδεθεί ακόμη η βάση D1. Ενημερώστε τον εκπαιδευτικό.</p>", 503);

    // Απορρίπτει υποβολές που έρχονται από άλλη ιστοσελίδα όταν δηλώνεται Origin.
    if (request.headers.get("origin") && request.headers.get("origin") !== url.origin)
      return page("<p>Μη έγκυρη προέλευση υποβολής.</p>", 403);

    // Η απλή φόρμα HTML στέλνει δεδομένα στη συγκεκριμένη μορφή.
    if (!(request.headers.get("content-type") || "").startsWith("application/x-www-form-urlencoded"))
      return page("<p>Μη έγκυρη μορφή υποβολής.</p>", 400);

    // Απορρίπτει υπερβολικά μεγάλα σώματα αιτημάτων (όριο πριν από την ανάγνωση).
    if (Number(request.headers.get("content-length") || 0) > 8192)
      return page("<p>Η υποβολή είναι πολύ μεγάλη.</p>", 413);

    // try/catch: χειρισμός σφαλμάτων του αιτήματος ή της βάσης D1.
    try {
      // Διαβάζει το σώμα της φόρμας ως κείμενο.
      const raw = await request.text();
      // Επαληθεύει το μέγεθος και όταν δεν γνωρίζουμε το Content-Length.
      if (new TextEncoder().encode(raw).length > 8192)
        return page("<p>Η υποβολή είναι πολύ μεγάλη.</p>", 413);

      // Μετατρέπει το κείμενο της φόρμας σε ζεύγη ονόματος και τιμής.
      const data = new URLSearchParams(raw);

      // Παίρνει τον κωδικό και αφαιρεί τυχόν κενά από την αρχή/το τέλος.
      const code = (data.get("code") || "").trim();

      // Ελέγχει εκ νέου τη μορφή του κωδικού στον Worker (όχι μόνο στον browser).
      if (!/^[A-Za-z0-9_-]{6,32}$/.test(code))
        return page("<p>Ελέγξτε τον κωδικό συμμετοχής.</p>"+back, 400);

      // Αρχικοποιεί τη λίστα των απαντήσεων και τη βαθμολογία.
      const answers = [];
      let score = 0;

      // Διατρέχει όλες τις ερωτήσεις μία προς μία.
      for (let i=0; i<QUESTIONS.length; i++) {
        const q = QUESTIONS[i];           // Η τρέχουσα ερώτηση.
        const answer = data.get("q"+i);   // Η επιλογή που έστειλε η φόρμα.

        // Απορρίπτει ελλιπείς ή μη έγκυρες αριθμητικές επιλογές.
        if (answer===null || !/^\d+$/.test(answer) || Number(answer)>=q.options.length)
          return page("<p>Απαντήστε σε όλες τις ερωτήσεις.</p>"+back, 400);

        // Μετατρέπει την επιλογή σε αριθμό και τη συγκρίνει με τη σωστή.
        const choice = Number(answer);
        const correct = choice===q.correct;

        // Σωστή απάντηση = +1. Λανθασμένη = +0.
        score += Number(correct);

        // Κρατά το κείμενο της ερώτησης, την επιλογή και το αποτέλεσμα.
        answers.push({question:q.text, answer:q.options[choice], correct});
      }

      // SELECT: αναζητά τον κωδικό στον πίνακα participants.
      // Το ? και η bind περνούν την τιμή ως παράμετρο (όχι ως μέρος του SQL κώδικα).
      const participant = await env.DB
        .prepare("SELECT code FROM participants WHERE code = ?")
        .bind(code)
        .first();

      // Άγνωστος κωδικός: δεν επιτρέπεται αποθήκευση απαντήσεων.
      if (!participant)
        return page("<p>Ο κωδικός δεν αναγνωρίζεται.</p>"+back, 400);

      // INSERT: καταχωρίζει μία υποβολή μαζί με τις απαντήσεις και τη βαθμολογία.
      // ON CONFLICT(code) DO NOTHING: ο ίδιος κωδικός δεν επιτρέπεται δεύτερη φορά.
      const result = await env.DB
        .prepare("INSERT INTO submissions (code, answers_json, score, total) VALUES (?, ?, ?, ?) ON CONFLICT(code) DO NOTHING")
        // JSON.stringify μετατρέπει τη λίστα απαντήσεων σε κείμενο JSON για τη βάση.
        .bind(code, JSON.stringify(answers), score, QUESTIONS.length)
        .run(); // Εκτελεί την εγγραφή στο D1.

      // Αν η D1 αναφέρει αποτυχία, μεταβαίνει στον χειρισμό σφάλματος.
      if (!result.success) throw new Error("D1 write failed");

      // Μηδέν νέες γραμμές: ο κωδικός έχει ήδη χρησιμοποιηθεί.
      if (result.meta.changes===0)
        return page("<p>Έχει ήδη υποβληθεί απάντηση με αυτόν τον κωδικό.</p>",409);

      // 201: η νέα υποβολή αποθηκεύτηκε επιτυχώς.
      return page(`<p>Οι απαντήσεις σας αποθηκεύτηκαν.</p><p>Βαθμολογία: <strong>${score} / ${QUESTIONS.length}</strong></p>`,201);
    } catch (error) {
      // Καταγράφει τεχνικό σφάλμα στον Worker, όχι στο δημόσιο HTML.
      console.error("Quiz submission failed:", error?.message);

      // Εμφανίζει γενικό μήνυμα αποτυχίας, χωρίς δεδομένα από τη βάση.
      return page("<p>Η υποβολή δεν αποθηκεύτηκε. Δοκιμάστε ξανά ή ενημερώστε τον εκπαιδευτικό.</p>"+back,503);
    }
  }
};
