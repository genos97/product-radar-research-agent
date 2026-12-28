export const CONTACT_ENDPOINT = "";
export const SUPPORT_EMAIL = "";

export const CONTACT_MAX_MESSAGE = 2000;

export interface ContactValues {
  name: string;
  email: string;
  topic: string;
  message: string;
  consent: boolean;
}

export interface ContactValidationResult {
  valid: boolean;
  errors: Partial<Record<keyof ContactValues, string>>;
}

const SIMPLE_EMAIL_RE = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;

export function validateContactForm(values: ContactValues): ContactValidationResult {
  const errors: Partial<Record<keyof ContactValues, string>> = {};

  if (!values.name.trim()) {
    errors.name = "Please enter your name.";
  }
  const email = values.email.trim();
  if (!email || email.length > 254 || !SIMPLE_EMAIL_RE.test(email)) {
    errors.email = "Please enter a valid email address.";
  }
  if (!values.topic.trim()) {
    errors.topic = "Please choose a topic.";
  }
  const msg = values.message.trim();
  if (!msg) {
    errors.message = "Please enter a message.";
  } else if (values.message.length > CONTACT_MAX_MESSAGE) {
    errors.message = `Message must be ${CONTACT_MAX_MESSAGE} characters or fewer.`;
  }
  if (!values.consent) {
    errors.consent = "Please accept the Privacy Policy to send a message.";
  }

  return {
    valid: Object.keys(errors).length === 0,
    errors,
  };
}

export function initContactForm(): void {
  const form = document.querySelector<HTMLFormElement>("#contact-form");
  if (!form) return;

  const nameEl = form.querySelector<HTMLInputElement>("#ct-name")!;
  const emailEl = form.querySelector<HTMLInputElement>("#ct-email")!;
  const topicEl = form.querySelector<HTMLSelectElement>("#ct-topic")!;
  const msgEl = form.querySelector<HTMLTextAreaElement>("#ct-message")!;
  const consentEl = form.querySelector<HTMLInputElement>("#ct-consent")!;
  const countEl = form.querySelector<HTMLElement>("#ct-count")!;
  const statusEl = form.querySelector<HTMLElement>("#ct-status")!;
  const submitBtn = form.querySelector<HTMLButtonElement>("#ct-submit")!;
  const emailLinkWrap = document.querySelector<HTMLElement>("#ct-direct-email");

  if (SUPPORT_EMAIL && emailLinkWrap) {
    emailLinkWrap.innerHTML = `Or email us directly at <a href="mailto:${SUPPORT_EMAIL}">${SUPPORT_EMAIL}</a>.`;
    emailLinkWrap.removeAttribute("hidden");
  }

  const readValues = (): ContactValues => ({
    name: nameEl.value,
    email: emailEl.value,
    topic: topicEl.value,
    message: msgEl.value,
    consent: consentEl.checked,
  });

  const setFieldError = (field: keyof ContactValues, msg?: string) => {
    const errEl = form.querySelector<HTMLElement>(`[data-ct-err="${field}"]`);
    if (errEl) errEl.textContent = msg ?? "";
  };

  const syncCounter = () => {
    const len = msgEl.value.length;
    countEl.textContent = `${len} / ${CONTACT_MAX_MESSAGE}`;
    countEl.classList.toggle("is-over", len > CONTACT_MAX_MESSAGE);
  };

  const validateField = (field: keyof ContactValues) => {
    const res = validateContactForm(readValues());
    setFieldError(field, res.errors[field]);
    return res;
  };

  nameEl.addEventListener("input", () => validateField("name"));
  emailEl.addEventListener("input", () => validateField("email"));
  topicEl.addEventListener("change", () => validateField("topic"));
  msgEl.addEventListener("input", () => {
    syncCounter();
    validateField("message");
  });
  consentEl.addEventListener("change", () => validateField("consent"));

  if (!CONTACT_ENDPOINT) {
    submitBtn.disabled = true;
    submitBtn.textContent = "Opening soon";
    statusEl.textContent = "Our support inbox opens soon.";
  }

  form.addEventListener("submit", async (e) => {
    e.preventDefault();
    const res = validateContactForm(readValues());
    (Object.keys(readValues()) as Array<keyof ContactValues>).forEach((k) => {
      setFieldError(k, res.errors[k]);
    });
    if (!res.valid) return;

    if (!CONTACT_ENDPOINT) {
      statusEl.textContent = "Our support inbox opens soon.";
      return;
    }

    submitBtn.disabled = true;
    submitBtn.textContent = "Sending...";
    try {
      const resp = await fetch(CONTACT_ENDPOINT, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(readValues()),
      });
      if (!resp.ok) throw new Error("Request failed");
      statusEl.textContent = "Thanks, your message has been sent.";
      form.reset();
      syncCounter();
    } catch {
      statusEl.textContent = "Could not send message right now. Please try again later.";
    } finally {
      submitBtn.disabled = false;
      submitBtn.textContent = "Send message";
    }
  });

  syncCounter();
}
