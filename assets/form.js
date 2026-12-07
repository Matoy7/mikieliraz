// Contact form.
// Set FORM_ENDPOINT to a form backend URL (e.g. Formspree / Web3Forms / Make webhook)
// that accepts a JSON POST. While it is empty, the form validates but does not send.
const FORM_ENDPOINT = "";

(function () {
  const form = document.getElementById("contact-form");
  if (!form) return;
  const status = document.getElementById("form-status");
  const defaultText = status.textContent;
  const button = form.querySelector('button[type="submit"]');

  const show = (text) => { status.textContent = text; };

  form.addEventListener("submit", async (e) => {
    e.preventDefault();

    const name = form.name.value.trim();
    const phone = form.phone.value.trim();
    const email = form.email.value.trim();

    if (!name || !phone) {
      show("נא למלא שם מלא וטלפון.");
      return;
    }
    if (email && !form.email.checkValidity()) {
      show("כתובת הדואר האלקטרוני אינה תקינה.");
      return;
    }

    if (!FORM_ENDPOINT) {
      show("שליחת הטופס תופעל בקרוב. בינתיים אפשר לפנות אלינו בטלפון.");
      return;
    }

    button.disabled = true;
    show("שולח…");
    try {
      const res = await fetch(FORM_ENDPOINT, {
        method: "POST",
        headers: { "Content-Type": "application/json", Accept: "application/json" },
        body: JSON.stringify(Object.fromEntries(new FormData(form))),
      });
      if (!res.ok) throw new Error(res.status);
      form.reset();
      show("תודה! הפנייה התקבלה ונחזור אליך בהקדם.");
    } catch {
      show("משהו השתבש בשליחה. נסו שוב בעוד רגע.");
    } finally {
      button.disabled = false;
      setTimeout(() => { if (status.textContent !== defaultText) show(defaultText); }, 8000);
    }
  });
})();
