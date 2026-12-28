import { ZxcvbnFactory } from "@zxcvbn-ts/core";
import * as zxcvbnCommonPackage from "@zxcvbn-ts/language-common";
import * as zxcvbnEnPackage from "@zxcvbn-ts/language-en";

let zxcvbnInstance: ZxcvbnFactory | null = null;
function getZxcvbn(): ZxcvbnFactory {
  if (!zxcvbnInstance) {
    zxcvbnInstance = new ZxcvbnFactory({
      translations: zxcvbnEnPackage.translations,
      graphs: zxcvbnCommonPackage.adjacencyGraphs,
      dictionary: {
        ...zxcvbnCommonPackage.dictionary,
        ...zxcvbnEnPackage.dictionary,
      },
    });
  }
  return zxcvbnInstance;
}

export function normalizeEmail(raw: string): string {
  return raw.trim().toLowerCase();
}

export function isValidEmailFormat(email: string): boolean {
  if (!email || email.length > 254) return false;
  return /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email);
}

export function validateEmailPair(emailRaw: string, confirmRaw: string): string | null {
  const email = normalizeEmail(emailRaw);
  const confirm = normalizeEmail(confirmRaw);
  if (!isValidEmailFormat(email)) {
    return "Enter a valid email address (max 254 characters).";
  }
  if (email !== confirm) {
    return "Email addresses do not match.";
  }
  return null;
}

export function maskEmail(emailRaw: string): string {
  const email = normalizeEmail(emailRaw);
  const at = email.indexOf("@");
  if (at <= 0) return email;
  const first = email[0];
  return `${first}•••${email.slice(at)}`;
}

export function normalizeUsername(raw: string): string {
  return raw.trim().toLowerCase();
}

export function validateUsernameFormat(raw: string): string | null {
  const name = normalizeUsername(raw);
  if (name.length < 3 || name.length > 20) {
    return "Username must be 3–20 characters.";
  }
  if (!/^[a-z]/.test(name)) {
    return "Username must start with a letter (a–z).";
  }
  if (!/^[a-z][a-z0-9_.]{2,19}$/.test(name)) {
    return "Use only lowercase letters, digits, '_' and '.'.";
  }
  if (name.includes("..")) {
    return "Username cannot contain '..'.";
  }
  if (name.endsWith(".")) {
    return "Username cannot end with '.'.";
  }
  return null;
}

export function generateUsernameSuggestions(rawBase: string): [string, string] {
  let clean = normalizeUsername(rawBase)
    .replace(/[^a-z0-9_.]/g, "")
    .replace(/\.{2,}/g, ".")
    .replace(/\.+$/g, "");
  if (!clean || !/^[a-z]/.test(clean)) {
    clean = "player";
  }
  const stem = clean.slice(0, 15).replace(/\.+$/g, "");
  const d1 = String(Math.floor(10 + Math.random() * 89));
  const d2 = String(Math.floor(100 + Math.random() * 899));
  return [`${stem}${d1}`.slice(0, 20), `${stem}_${d2}`.slice(0, 20)];
}

export function validatePassword(
  password: string,
  confirmPassword: string,
  username?: string | null,
  email?: string | null,
): string | null {
  if (password.length < 10) {
    return "Password must be at least 10 characters.";
  }
  const utf8Bytes = new TextEncoder().encode(password).length;
  if (password.length > 64 || utf8Bytes > 64) {
    return "Password must be at most 64 characters.";
  }
  if (password !== confirmPassword) {
    return "Passwords do not match.";
  }
  const lowerPw = password.toLowerCase();
  if (username && username.trim().length >= 3 && lowerPw.includes(username.trim().toLowerCase())) {
    return "Password cannot contain your username.";
  }
  if (email) {
    const localPart = normalizeEmail(email).split("@")[0] ?? "";
    if (localPart.length >= 3 && lowerPw.includes(localPart)) {
      return "Password cannot contain your email name.";
    }
  }
  return null;
}

export function evaluatePasswordStrength(password: string, userInputs: string[] = []): {
  score: 0 | 1 | 2 | 3 | 4;
  label: string;
  warning: string;
} {
  if (!password) {
    return { score: 0, label: "Too short", warning: "" };
  }
  const res = getZxcvbn().check(password, userInputs);
  const labels = ["Very weak", "Weak", "Fair", "Strong", "Very strong"];
  return {
    score: res.score,
    label: labels[res.score] ?? "Weak",
    warning: res.feedback.warning ?? "",
  };
}

export interface AppLoginParams {
  port: number;
  state: string;
  challenge: string;
}

export function validateAppLoginParams(params: URLSearchParams): {
  ok: true;
  value: AppLoginParams;
} | {
  ok: false;
  error: string;
} {
  const portStr = params.get("port") ?? "";
  const state = params.get("state") ?? "";
  const challenge = params.get("challenge") ?? "";

  if (!/^\d+$/.test(portStr)) {
    return { ok: false, error: "Invalid callback port." };
  }
  const port = Number.parseInt(portStr, 10);
  if (!Number.isInteger(port) || port < 1024 || port > 65535) {
    return { ok: false, error: "Callback port must be between 1024 and 65535." };
  }
  if (!/^[A-Za-z0-9_-]{16,128}$/.test(state)) {
    return { ok: false, error: "Invalid sign-in state parameter." };
  }
  if (!/^[A-Za-z0-9_-]{43}$/.test(challenge)) {
    return { ok: false, error: "Invalid PKCE challenge parameter." };
  }
  return { ok: true, value: { port, state, challenge } };
}
