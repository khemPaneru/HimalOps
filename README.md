# HimalOps — Enterprise IT Administration Lab

I started HimalOps to get more hands-on practice with Microsoft cloud administration. I wanted a place where I could experiment with configurations, make mistakes, troubleshoot issues and understand how different services work together without affecting a production environment.

HimalOps is a personal, AI-assisted development project inspired by Microsoft's documented administration workflows. It is an independent simulator, not a Microsoft product or a live Microsoft tenant.

## Try it out

- [Open the guest lab](https://khempaneru.github.io/HimalOps/) — no account required.
- [Open the cloud-enabled lab](https://khempaneru.github.io/HimalOps/cloud-preview.html) — optional cloud saving with a pre-created HimalOps account.

## What you can practice

The lab starts with a fictional organization, 31 sample identities and 22 device records. Supported workflows share the same simulated tenant, allowing changes in one workspace to affect another.

| Workspace | Practice areas |
| --- | --- |
| Microsoft 365 | User onboarding, groups, licenses and service administration |
| Microsoft Entra ID | MFA, Conditional Access, RBAC, PIM, external identities and sign-in logs |
| Microsoft Intune | Device enrollment, compliance, configuration, Autopilot, ESP, EPM and remediations |
| Exchange Online | Mailboxes, delegation, mail flow and message trace |
| Defender and Purview | Incidents, quarantine, sensitivity labels, DLP and retention |
| SharePoint and Teams | Membership, sharing, access and selected policies |
| Azure and Active Directory | Resource inventory, role assignments, OUs, Group Policy and hybrid identity |
| Automation | Selected PowerShell commands and Microsoft Graph API operations, emulated locally |
| Employee workspace | Simulated sign-in, device setup and access testing |

### Example workflow

Create a fictional employee, assign a license, add group membership, configure Conditional Access, enroll a simulated device and evaluate compliance. Then test the employee's sign-in and investigate the results. Selected changes also support simulated second-administrator approval.

## Technology stack

- **HTML, CSS and JavaScript:** interface and simulation engine
- **Git and GitHub:** version control
- **GitHub Pages:** static web hosting
- **Supabase Auth:** independent training account authentication
- **PostgreSQL (JSONB):** persistent tenant snapshots
- **Browser localStorage:** guest-mode persistence

## Cloud architecture

```mermaid
flowchart TD
    A[HimalOps browser application] --> B[Simulation engine]
    B --> C[Guest localStorage]
    B --> D[Optional Supabase client]
    D --> E[Supabase Auth]
    D --> F[Data API]
    F --> G[PostgreSQL tenant snapshot]
```

Cloud mode stores a JSON snapshot per authenticated account in the `himalops_tenants` table. Row-level security policies restrict access by owner, and revision checks detect conflicting saves. Initial sign-in and database saving have been demonstrated; independent account isolation, conflict handling and comprehensive cross-device testing remain outstanding. This is snapshot persistence, not real-time shared tenant administration.

## Getting started locally

```bash
git clone https://github.com/khemPaneru/HimalOps.git
cd HimalOps
python -m http.server 8000
```

Open http://localhost:8000/ in your browser. Guest mode does not require Supabase. For an independent cloud deployment, see [CLOUD-SETUP.md](CLOUD-SETUP.md) and [the database schema](supabase/schema.sql).

## Demo

Explore the [live guest lab](https://khempaneru.github.io/HimalOps/) to see the dashboards and administration workflows. Dedicated screenshot assets have not yet been added to this repository.

## What's next

- Expand policy configuration and troubleshooting scenarios.
- Improve portal layouts, accessibility and mobile usability.
- Extend the local PowerShell and Graph emulators.
- Add more browser and cloud integration tests.

## Limitations

This lab simulates selected Microsoft administration workflows. It does not enroll real devices, deliver Exchange email, execute native PowerShell, connect to Microsoft Graph or create actual Azure resources. Licensing, permissions and policy behavior are simplified. The two simulated administrator identities are not actual shared cloud accounts.

Use fictional data only and never enter employer credentials, secrets or production records.

## Documentation

- [Development history](CHANGELOG.md)
- [Earlier release notes](PREVIOUS-RELEASES.md)
- [Cloud setup and testing](CLOUD-SETUP.md)
- [Microsoft Learn — Entra](https://learn.microsoft.com/en-us/entra/)
- [Microsoft Learn — Intune](https://learn.microsoft.com/en-us/intune/)
- [Microsoft Learn — Microsoft 365 administration](https://learn.microsoft.com/en-us/microsoft-365/admin/)
- [Fluent design guidance](https://fluent2.microsoft.design/)

I'm continuing to develop this project as part of my learning journey in enterprise IT, identity management and cloud administration. Feedback and suggestions are welcome.
