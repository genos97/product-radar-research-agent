import { describe, expect, it } from "vitest";
import {
  evaluatePasswordStrength,
  generateUsernameSuggestions,
  maskEmail,
  normalizeEmail,
  validateAppLoginParams,
  validateEmailPair,
  validatePassword,
  validateUsernameFormat,
} from "../src/lib/validation.ts";

describe("email validation & masking", () => {
  it("normalizes and validates matching emails", () => {
    expect(normalizeEmail("  User@Example.COM ")).toBe("user@example.com");
    expect(validateEmailPair("  User@Example.com", "user@example.com ")).toBeNull();
    expect(validateEmailPair("a@b.com", "a@c.com")).toBe("Email addresses do not match.");
    const tooLong = `${"a".repeat(250)}@b.com`;
    expect(validateEmailPair(tooLong, tooLong)).not.toBeNull();
  });

  it("masks email addresses without leaking length", () => {
    expect(maskEmail("vikram@gmail.com")).toBe("v•••@gmail.com");
  });
});

describe("username validation & suggestions", () => {
  it("enforces 3-20 chars, starts with letter, no .. or trailing .", () => {
    expect(validateUsernameFormat("ab")).not.toBeNull();
    expect(validateUsernameFormat("1abc")).not.toBeNull();
    expect(validateUsernameFormat("ab..cd")).not.toBeNull();
    expect(validateUsernameFormat("abcd.")).not.toBeNull();
    expect(validateUsernameFormat("a".repeat(21))).not.toBeNull();
    expect(validateUsernameFormat("Abc_123.x")).toBeNull();
  });

  it("generates two valid suggestions fitting 20 chars", () => {
    const [s1, s2] = generateUsernameSuggestions("very_long_username_here");
    expect(s1).not.toBe(s2);
    expect(validateUsernameFormat(s1)).toBeNull();
    expect(validateUsernameFormat(s2)).toBeNull();
  });
});

describe("password validation & zxcvbn", () => {
  it("enforces NIST 800-63B bounds and rejects username/email substrings", () => {
    expect(validatePassword("short", "short")).not.toBeNull();
    expect(validatePassword("a".repeat(65), "a".repeat(65))).not.toBeNull();
    expect(validatePassword("validPassphrase1", "validPassphrase2")).toBe("Passwords do not match.");
    expect(validatePassword("my_vikram_pass99", "my_vikram_pass99", "vikram", "x@y.com")).toBe(
      "Password cannot contain your username.",
    );
    expect(validatePassword("hello_alice_world", "hello_alice_world", "bob", "Alice@example.com")).toBe(
      "Password cannot contain your email name.",
    );
    expect(validatePassword("correct horse battery staple", "correct horse battery staple", "bob", "a@b.com")).toBeNull();
  });

  it("evaluates password strength using zxcvbn-ts", () => {
    const weak = evaluatePasswordStrength("password123");
    const strong = evaluatePasswordStrength("correct horse battery staple 99");
    expect(strong.score).toBeGreaterThan(weak.score);
  });
});

describe("/app-login parameter validation", () => {
  const validChallenge = "E9Melhoa2OwvFrEMTJguCHaoeK1t8URWbuGJSstw-cM";
  const validState = "state_token_1234567890";

  it("accepts valid port, state, and 43-char base64url challenge", () => {
    const p = new URLSearchParams({ port: "54321", state: validState, challenge: validChallenge });
    const res = validateAppLoginParams(p);
    expect(res.ok).toBe(true);
    if (res.ok) {
      expect(res.value.port).toBe(54321);
    }
  });

  it("rejects privileged/out-of-range ports and malformed challenge", () => {
    expect(
      validateAppLoginParams(new URLSearchParams({ port: "80", state: validState, challenge: validChallenge })).ok,
    ).toBe(false);
    expect(
      validateAppLoginParams(new URLSearchParams({ port: "70000", state: validState, challenge: validChallenge })).ok,
    ).toBe(false);
    expect(
      validateAppLoginParams(new URLSearchParams({ port: "54321", state: validState, challenge: "short" })).ok,
    ).toBe(false);
  });
});
