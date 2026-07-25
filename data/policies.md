# TechNova Policies

## Service Level Agreement (SLA)

Enterprise customers are guaranteed 99.9% uptime measured monthly. If uptime falls below this threshold, customers receive service credits as follows:
- 99.0% - 99.9% uptime: 10% credit on monthly bill
- 95.0% - 99.0% uptime: 25% credit on monthly bill
- Below 95.0% uptime: 50% credit on monthly bill

Credits must be requested within 30 days of the incident via support@technova.example with reference to the status page incident ID.

## Acceptable Use Policy

Users may not use TechNova to store or transmit illegal content, malware, or content that infringes on intellectual property rights. Accounts found in violation may be suspended without notice. Repeated violations result in permanent termination without refund.

Automated scraping of other users' data, attempts to bypass rate limits, and reverse engineering of the platform are prohibited under the Terms of Service.

## Data Retention Policy

- Active account data: retained indefinitely while the account is active
- Cancelled account data: retained for 90 days, then permanently deleted
- Deleted account data: retained for 30 days (grace period), then permanently deleted
- Backup data: rolling 35-day backup retention for disaster recovery purposes only; not user-accessible

## Change Management

Major feature changes are announced at least 14 days in advance via email and the in-app changelog. Breaking API changes are announced at least 90 days in advance, and we maintain backward compatibility for deprecated endpoints for a minimum of 6 months.

## Payment Failure Policy

If a payment fails, we retry 3 times over 7 days. If all retries fail, the account is downgraded to the Free plan, but no data is deleted. Customers can update payment details and immediately restore their previous plan within 30 days without losing any configuration.
