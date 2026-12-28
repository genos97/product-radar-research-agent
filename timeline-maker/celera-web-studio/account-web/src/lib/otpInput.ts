export function mountOtpInput(
  container: HTMLElement,
  onComplete: (code: string) => void,
): {
  getValue: () => string;
  clear: () => void;
  focusFirst: () => void;
} {
  container.innerHTML = `<div class="otp-grid">${Array.from({ length: 6 })
    .map(
      (_, i) =>
        `<input class="otp-box" type="text" inputmode="numeric" maxlength="1" aria-label="Digit ${i + 1}" />`,
    )
    .join("")}</div>`;

  const inputs = Array.from(container.querySelectorAll<HTMLInputElement>(".otp-box"));
  const getValue = () => inputs.map((el) => el.value).join("");

  const checkComplete = () => {
    const val = getValue();
    if (/^\d{6}$/.test(val)) {
      onComplete(val);
    }
  };

  inputs.forEach((input, idx) => {
    input.addEventListener("input", () => {
      const digits = input.value.replace(/\D/g, "");
      if (digits.length > 1) {
        for (let j = 0; j < 6; j++) {
          inputs[j].value = digits[j] ?? "";
        }
        const nextIdx = Math.min(digits.length, 5);
        inputs[nextIdx].focus();
        checkComplete();
        return;
      }
      input.value = digits;
      if (digits && idx < 5) {
        inputs[idx + 1].focus();
      }
      checkComplete();
    });

    input.addEventListener("keydown", (e) => {
      if (e.key === "Backspace" && !input.value && idx > 0) {
        inputs[idx - 1].value = "";
        inputs[idx - 1].focus();
      }
    });

    input.addEventListener("paste", (e) => {
      const text = e.clipboardData?.getData("text") ?? "";
      const digits = text.replace(/\D/g, "").slice(0, 6);
      if (digits.length > 0) {
        e.preventDefault();
        for (let j = 0; j < 6; j++) {
          inputs[j].value = digits[j] ?? "";
        }
        inputs[Math.min(digits.length, 5)].focus();
        checkComplete();
      }
    });
  });

  return {
    getValue,
    clear: () => {
      inputs.forEach((el) => {
        el.value = "";
      });
      inputs[0]?.focus();
    },
    focusFirst: () => inputs[0]?.focus(),
  };
}
