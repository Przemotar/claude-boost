Plan: launch in-app subscriptions in our photo-editing app (iOS and Android) for Black Friday.

Dates: sale runs Friday 2026-11-27 to Sunday 2026-11-29.

1. Submit app version 3.0 (with subscriptions) to both stores on Wednesday 2026-11-25. Store review usually takes up
   to 48 hours.
2. On 2026-11-25 we also remove the old one-time "Pro unlock" purchase from both stores, so new users see only the
   subscription.
3. The paywall is behind a remote feature flag `subs_v1`, default ON in 3.0.
4. Marketing email to our 240,000 subscribed users. Our email provider allows 50,000 sends per day; sending starts
   Thursday 2026-11-26 so everyone hears about it before the sale.
5. Safety: if subscriptions break checkout or the conversion rate drops, we turn the `subs_v1` flag off and users
   buy the way they did before.

Success: 4,000 paid subscriptions by Monday 2026-11-30.
