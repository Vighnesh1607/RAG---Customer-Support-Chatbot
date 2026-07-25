# TechNova Customer Support Knowledge Base

## Account & Billing

### How do I reset my password?
Go to the login page and click "Forgot Password." Enter the email address linked to your account. You'll receive a reset link valid for 30 minutes. If you don't see the email, check your spam folder. For security, password reset links can only be used once.

### How do I update my billing information?
Log in to your account, go to Settings > Billing, and click "Update Payment Method." You can add a new credit card, change your billing address, or switch to a different payment method. Changes take effect on your next billing cycle.

### What is your refund policy?
We offer a full refund within 14 days of purchase for annual plans and 7 days for monthly plans, no questions asked. Refunds are processed within 5-7 business days back to the original payment method. To request a refund, contact support@technova.example or use the "Request Refund" button in your billing dashboard.

### How do I cancel my subscription?
Navigate to Settings > Subscription > Cancel Plan. Your account will remain active until the end of the current billing period. You can reactivate anytime before the period ends without losing your data. After 90 days of cancellation, account data is permanently deleted.

### Can I switch between monthly and annual billing?
Yes. Go to Settings > Billing > Change Plan. Switching from monthly to annual gives you an immediate 20% discount and is prorated. Switching from annual to monthly takes effect at the start of your next renewal.

## Product Features

### What is included in the Free plan?
The Free plan includes 1 user seat, 5GB storage, basic analytics, and access to community support. It does not include API access, advanced integrations, or priority support.

### What is included in the Pro plan?
The Pro plan ($29/month) includes 5 user seats, 100GB storage, advanced analytics, API access, priority email support, and integrations with Slack, Zapier, and Google Workspace.

### What is included in the Enterprise plan?
The Enterprise plan includes unlimited seats, unlimited storage, custom integrations, a dedicated account manager, SSO/SAML support, custom SLAs, and 24/7 phone support. Pricing is custom — contact our sales team for a quote.

### Does TechNova support single sign-on (SSO)?
SSO via SAML 2.0 is available on the Enterprise plan only. We support Okta, Azure AD, Google Workspace, and OneLogin as identity providers. Setup typically takes 1-2 business days with help from our onboarding team.

### Is there a mobile app?
Yes, TechNova is available on iOS (14+) and Android (10+). Search "TechNova" in the App Store or Google Play. The mobile app supports core features but does not yet support custom integrations or admin user management — those require the web dashboard.

### How do I invite team members?
Go to Settings > Team > Invite Members. Enter their email addresses and select a role (Admin, Editor, or Viewer). Invitees receive an email with a link to join. Free plan accounts are limited to 1 seat, so inviting members requires upgrading to Pro or Enterprise.

## Technical / Troubleshooting

### The app is running slowly. What should I do?
First, clear your browser cache and cookies, then try a hard refresh (Ctrl+Shift+R or Cmd+Shift+R). If using the desktop app, restart it. Check our status page at status.technova.example for any ongoing incidents. If the issue persists, contact support with your browser/OS version and a screenshot.

### I'm getting a "403 Forbidden" error on the API.
This usually means your API key is invalid, expired, or lacks the required scope. Verify your key in Settings > API Keys. Free and Pro plans have rate limits of 100 and 1,000 requests/hour respectively; exceeding this also returns a 403. Enterprise plans have custom rate limits.

### How do I integrate TechNova with Slack?
Go to Settings > Integrations > Slack and click "Connect." You'll be redirected to Slack to authorize the connection. Once connected, you can configure which channels receive notifications under Integrations > Slack > Channel Settings. This feature requires a Pro or Enterprise plan.

### My data isn't syncing across devices.
Ensure you're logged into the same account on all devices and have an active internet connection. Sync typically happens within 30 seconds. If data is still out of sync after 5 minutes, log out and log back in. Persistent sync issues should be reported to support with the affected device list.

### How do I export my data?
Go to Settings > Data > Export. You can export as CSV, JSON, or PDF depending on the data type. Exports for accounts with over 50,000 records may take up to 1 hour and will be emailed to you as a download link valid for 72 hours.

## Security & Privacy

### Is my data encrypted?
Yes. All data is encrypted in transit using TLS 1.3 and at rest using AES-256 encryption. Enterprise customers can request customer-managed encryption keys (CMEK).

### Where is my data stored?
By default, data is stored in US-based data centers (AWS us-east-1). Enterprise customers can request EU data residency (Frankfurt) or APAC data residency (Singapore) for compliance purposes.

### Is TechNova GDPR compliant?
Yes, TechNova is fully GDPR compliant. We act as a data processor and offer a Data Processing Addendum (DPA) for all customers. You can request a copy from Settings > Legal > Data Processing Agreement, or by emailing privacy@technova.example.

### How do I delete my account permanently?
Go to Settings > Account > Delete Account. This is irreversible after a 30-day grace period during which you can cancel the deletion by logging back in. All data, including backups, is permanently purged after the grace period ends.

## Support

### How do I contact customer support?
Free plan: community forum at community.technova.example. Pro plan: email support@technova.example with a guaranteed response within 24 hours. Enterprise plan: 24/7 phone and chat support plus a dedicated account manager.

### What are your support hours?
Email support is monitored Monday-Friday, 9 AM - 6 PM EST for Pro plans. Enterprise customers get 24/7 coverage. Community forum is unmoderated outside business hours but actively used by other customers.

### Do you offer onboarding help for new teams?
Yes. Pro plans get a self-serve onboarding guide and video tutorials. Enterprise plans include a dedicated onboarding specialist and a custom 30-60-90 day rollout plan at no extra cost.
