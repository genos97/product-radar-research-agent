export type PaidPlanId = "pro_monthly" | "pro_yearly";
export type PlanId = PaidPlanId | "pro_promo";
export type ProviderId = "razorpay" | "mor" | "msstore" | "promo";
export type BillingCurrency = "INR" | "USD";
export type CheckoutMode = "subscription" | "onetime";
export type SubscriptionStatus = "pending" | "active" | "past_due" | "cancelled" | "expired";

export interface CheckoutResult {
  provider: "razorpay" | "mor";
  mode?: CheckoutMode;
  key_id?: string;
  subscription_id?: string;
  order_id?: string;
  amount?: number;
  currency?: BillingCurrency;
  url?: string;
}

export interface SubscriptionUpdate {
  event_id?: string;
  event_type: string;
  provider_sub_id: string;
  user_id?: string;
  plan_id?: PlanId;
  status: SubscriptionStatus;
  current_period_end?: string | null;
  duration_days?: number;
  cancel_at_period_end?: boolean;
}

export interface SubscriptionRecord {
  id: string;
  user_id: string;
  provider: ProviderId;
  provider_sub_id: string;
  plan_id: PlanId;
  status: SubscriptionStatus;
  current_period_end: string | null;
  cancel_at_period_end: boolean;
  created_at?: string;
  updated_at?: string;
}

export interface EntitlementState {
  plan: "free" | "pro";
  pro_until: string | null;
}

export interface TimelineUsageState {
  free_trial_used: boolean;
  total_exports: number;
}

export interface TimelineConsumeResult extends TimelineUsageState {
  allowed: boolean;
  source: "pro" | "free_trial" | "paywall";
  is_pro: boolean;
}

export interface BillingProvider {
  createCheckout(
    u: { userId: string; email: string },
    planId: PaidPlanId,
    currency?: BillingCurrency,
    mode?: CheckoutMode,
  ): Promise<CheckoutResult>;
  verifyWebhook(rawBody: string, headers: Headers): Promise<boolean>;
  toSubscriptionUpdate(event: unknown, headerEventId?: string | null): SubscriptionUpdate | null;
  cancelAtPeriodEnd(providerSubId: string): Promise<void>;
  resume(providerSubId: string): Promise<void>;
}

export interface BillingStore {
  getUserFromAuthHeader(authHeader: string): Promise<{ id: string; email: string | null } | null>;
  getCurrentEntitlement(userId: string): Promise<EntitlementState>;
  getLatestManageableSubscription(userId: string): Promise<SubscriptionRecord | null>;
  getSubscriptionByProviderId(
    provider: ProviderId,
    providerSubId: string,
  ): Promise<SubscriptionRecord | null>;
  upsertSubscription(row: {
    user_id: string;
    provider: ProviderId;
    provider_sub_id: string;
    plan_id: PlanId;
    status: SubscriptionStatus;
    current_period_end?: string | null;
    cancel_at_period_end?: boolean;
    updated_at: string;
  }): Promise<void>;
  recordPaymentEventIfNew(row: {
    provider: ProviderId;
    event_id: string;
    type: string;
    payload: unknown;
    received_at: string;
  }): Promise<boolean>;
  markPaymentEventProcessed(provider: ProviderId, eventId: string, processedAt: string): Promise<void>;
  markPaymentEventError(provider: ProviderId, eventId: string, errorMsg: string): Promise<void>;
  redeemPromoCode(
    userId: string,
    codeHashHex: string,
  ): Promise<{ ok: boolean; pro_until: string | null }>;
  getTimelineUsage?(userId: string): Promise<TimelineUsageState>;
  consumeTimelineExport?(userId: string): Promise<TimelineConsumeResult>;
}
