"""
Evaluation dataset for RAGAS: hand-written questions with ground-truth answers,
based on the knowledge base in data/. Used by evaluate_ragas.py.

Add more rows here to expand coverage as your knowledge base grows.
"""

EVAL_QUESTIONS = [
    {
        "question": "How do I reset my password?",
        "ground_truth": (
            "Go to the login page and click 'Forgot Password', enter your account email, "
            "and you'll get a reset link valid for 30 minutes. Check spam if you don't see it. "
            "The link can only be used once."
        ),
    },
    {
        "question": "What is your refund policy?",
        "ground_truth": (
            "Full refunds are available within 14 days of purchase for annual plans and 7 days "
            "for monthly plans, no questions asked. Refunds are processed within 5-7 business days "
            "to the original payment method."
        ),
    },
    {
        "question": "What's included in the Pro plan?",
        "ground_truth": (
            "The Pro plan costs $29/month and includes 5 user seats, 100GB storage, advanced "
            "analytics, API access, priority email support, and integrations with Slack, Zapier, "
            "and Google Workspace."
        ),
    },
    {
        "question": "Does TechNova support SSO?",
        "ground_truth": (
            "Yes, SSO via SAML 2.0 is available, but only on the Enterprise plan. Supported "
            "identity providers are Okta, Azure AD, Google Workspace, and OneLogin. Setup takes "
            "1-2 business days."
        ),
    },
    {
        "question": "I'm getting a 403 Forbidden error on the API, what should I do?",
        "ground_truth": (
            "A 403 error usually means the API key is invalid, expired, or lacks the required "
            "scope, or you've exceeded your rate limit (100 requests/hour on Free, 1,000/hour on "
            "Pro). Check your API key in Settings > API Keys."
        ),
    },
    {
        "question": "Is my data encrypted?",
        "ground_truth": (
            "Yes, all data is encrypted in transit using TLS 1.3 and at rest using AES-256. "
            "Enterprise customers can request customer-managed encryption keys (CMEK)."
        ),
    },
    {
        "question": "How long until my account data is deleted after I cancel?",
        "ground_truth": (
            "After cancellation, account data is retained for 90 days before being permanently "
            "deleted. If you delete your account directly, there's a 30-day grace period before "
            "permanent deletion."
        ),
    },
    {
        "question": "What happens if my payment fails?",
        "ground_truth": (
            "We retry payment 3 times over 7 days. If all retries fail, the account is downgraded "
            "to the Free plan but no data is deleted. You can restore your previous plan within 30 "
            "days by updating payment details."
        ),
    },
    {
        "question": "Can I use TechNova on my phone?",
        "ground_truth": (
            "Yes, TechNova has iOS (14+) and Android (10+) apps available in the App Store and "
            "Google Play. The mobile app supports core features but not custom integrations or "
            "admin user management, which require the web dashboard."
        ),
    },
    {
        "question": "What's the uptime guarantee for Enterprise customers?",
        "ground_truth": (
            "Enterprise customers are guaranteed 99.9% uptime measured monthly. If uptime falls "
            "below that, they receive service credits: 10% for 99.0-99.9%, 25% for 95.0-99.0%, "
            "and 50% credit below 95.0% uptime."
        ),
    },
]
