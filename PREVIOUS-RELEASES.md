# HimalOps V6 — Enterprise Cloud Administration Simulator

Independent AI-assisted training simulator. No affiliation with Microsoft. Fictional data only. Do not enter real passwords, tenant identifiers, API keys, employee information or production data.

## Start
Open `HimalOps-v6-standalone.html` directly in Chrome/Edge (all resources embedded), or open this folder's `index.html` with the adjacent scripts intact. GitHub Pages: upload the contents of the folder into a repository, then Settings > Pages > Deploy from a branch > main > /(root). The website is static; no subscription, server, or real cloud identity is required. Each browser maintains its own tenant in localStorage when supported. Export a backup from Microsoft 365 > Tenant settings. V5.2 retains the V5 storage key; the original default administrator display name and UPN are migrated when possible (an existing conflicting UPN is preserved). Browser storage for different local file paths can differ; export and import a backup to transfer existing practice data. An older JSON backup can be imported, but back it up first; old northstar.example strings are migrated to himalops.example on import. Do not upload backups containing personal data to GitHub.

## Branding and identity
Company name: HimalOps. Primary admin display name: Khem Paneru. Domain: `himalops.example` (fictional reserved domain). V5.2 removes all Himalayan artwork and the image logo, replaces the home screen with live tenant metrics and linked administrative tasks, and retains Microsoft-style portal titles and the admin-center launcher. No affiliation or actual Microsoft sign-in.

## Primary administrators and review
- khem.paneru@himalops.example and aashis.panti@himalops.example are the fixed primary simulated Global Administrators. An emergency access account also exists and is not a routine reviewer.
- Switch the administrator using the header. This is role-play, not actual authentication or separate login sessions. For public release consider fictional aliases or obtain permission to use another person's name.
- Routine user creation and normal administration can proceed directly. Selected sensitive changes (Conditional Access, directory role assignments, Security Defaults, emergency group edits, authentication targeting and policy settings, device join/enrollment settings, compliance and configuration profiles, selected Intune destructive actions and other protected forms) are queued. Submit a business justification, then use the other administrator to open Change approvals and approve or reject with review notes. Self-approval is blocked. Approvals apply the original requested change; edited existing targets are checked for stale state. Validation failures are recorded. Audit records identify the requester and reviewer. The two fixed reviewers cannot be removed through the standard UI.
- This is a deliberately simplified tenant-wide training workflow inspired by Intune Multi Admin Approval. Real Entra does not provide universal two-person approval for all these changes; Intune MAA and PIM have distinct supported operations and licensing requirements. The approval guard covers selected UI operations only, not a production security boundary or every possible mutation. Browser tools, backups, simulations and other code paths can bypass it.

## V5 added working workflows
- Entra device settings: scope corporate Windows joining by group, quota, simulated MFA registration requirement, joining user local administrator metadata. Enrollment through Employee > Company Portal checks these settings. This is not actual Windows join, authentication or local group membership enforcement.
- Authentication method targeting: groups and exclusions, combined with the existing method enablement setting and used by registration and sign-in checks.
- Windows compliance: assigned and excluded groups; firewall, antivirus, secure boot, TPM, BitLocker, security updates, screen lock, minimum Windows build and maximum simulated Defender risk. Multiple rules combine. Tenant setting for devices without assigned policies. Sync writes reasons and updates device compliance used by the Entra sign-in engine.
- Settings catalog: selected settings applied on sync, conflicting assignments reported. Device posture & reports lets you deliberately change fictional endpoint state and review results.
- Windows update simulation: quality/feature deferrals based on fictional release age, conflicting deferrals detected, restart simulation, quality posture or feature build updated on completion. No real update service.

## Existing workspaces
Microsoft 365 (user/group lifecycle, license-based mailbox provisioning, bulk users, domains and service health); Entra (CA, MFA/TAP, SSPR, risk, PIM, app registrations, enterprise apps, guest invitations, governance, sign-in/audit logs); Intune (enrollment, Autopilot records and deployment, device lifecycle, applications and policy assignment); Exchange (mailboxes, aliases, forwarding, delegation, mail flow and trace); Defender (incident, isolation, quarantine and basic hunting); Purview (labels, DLP, retention and basic eDiscovery); SharePoint, Teams, Azure, Active Directory and Entra Connect, simulated Graph/PowerShell, Employee access tests.

## Practice
Create a user and assign E3; enroll a Windows device as that user through Employee > Company Portal. Create a Windows compliance rule, request approval and switch reviewer. Change device posture, sync and inspect failures. Create a CA rule requiring compliance, approve it with the other admin, use What If or Sign-in simulator to test access. Use Settings catalog to fix posture and resync, then test access again. Review audit logs.

## Limits
All behavior is local simulation. There is no live Microsoft tenant, real credential validation, actual Graph/PowerShell, device enrollment, network, email, VM, Microsoft authentication, backend, or genuine multi-user access. Some features remain configuration-only, including GPOs and connectors. Model coverage and UI differ from Microsoft services. No guarantee that every setting or licensing combination behaves exactly like production. Use Microsoft Learn and a licensed isolated tenant for exact practice. No public deployment has been performed.

## Tests
`CHROMIUM_PATH=/usr/bin/chromium python tests/operations.py` (Python Playwright + Chromium required only for tests). In V5/V5.1, all 118 navigation entries opened without JavaScript errors. Earlier automated tests exercised user/mailbox creation, CA request and approval, rejection, self-approval prevention, audit attribution, role assignment approval, device wipe approval, Windows compliance, catalog remediation, CA evaluation, join restrictions, MFA targeting, update ring deferral and restart. Tests load the combined code into Chromium, rather than a live hosted URL. V5.2 JavaScript syntax checks passed, and a focused Chromium test confirmed the image-free dashboard, user shortcut, and Entra and Intune navigation. The full V5.2 regression run timed out; its results are not confirmed. The tests in `tests/operations.py` are the current V5 test suite; earlier version tests are not included because they predate approval gates.

## References
- https://learn.microsoft.com/en-us/intune/fundamentals/role-based-access-control/multi-admin-approval
- https://learn.microsoft.com/en-us/intune/device-security/compliance/ref-windows-settings
- https://learn.microsoft.com/en-us/entra/identity/devices/manage-device-identities

Source: index.html, styles.css, app.js, cloud.js, enterprise.js, himalops.js, operations.js, branding.js, tests/operations.py. No npm dependencies. 

## V6 interface and employee lifecycle
- Microsoft-style names and grouped expandable admin navigation; HimalOps is the tenant organization, with no mountain imagery. Global search locates user/device records and admin pages.
- A pristine tenant seeds 24 additional fictional employees and 18 devices (31 total identities including admin and recovery accounts; 22 devices). Existing customized tenants can add sample workforce via Home > Organization; no existing accounts are overwritten. Seat inventory expands if necessary during sample generation only.
- Microsoft 365 > Users > Active users > Add a user opens a three-stage wizard with verified-domain, duplicate UPN and license seat validation. Creation and license changes provision or disable simulated mailboxes. Entra retains the original directory editor.
- User details include profile properties, groups, licenses, authentication methods, devices, roles, sign-in logs and mail. New actions modify the shared directory and produce audit records. Password reset clears simulated lockout, not real credentials. Device details expose compliance, managed apps, recovery-key placeholder and action history. No actual BitLocker keys are stored.
- Original policy, device enrollment and two-admin review engines retained. Some workflows remain simplified or configuration-only. The sample data is fictional; do not enter real passwords or employee data.
- Current tests: `python tests/workspace.py` and `python tests/operations.py` passed in Chromium with the application loaded as HTML, including 118 page render checks, employee wizard, mailbox creation, user properties, group and license changes, device navigation, global search, CA approval, Windows compliance, catalog remediation, enrollment restriction, role assignment approval and wipe approval. Tests do not cover every setting or guarantee exact Microsoft behavior. Browser storage is restricted in the test harness; persistence on the user's browser is not independently verified. Earlier tests target older UI and are excluded from this release.
- For public hosting, obtain permission for the named second administrator or anonymize it. Independent simulator, not official Microsoft software.
