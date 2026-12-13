# HimalOps — Microsoft cloud administration training simulator (V7)

Independent AI-assisted learning project. HimalOps is the fictional organization; Microsoft product names identify the administration workflows being studied. This is not a Microsoft product, purchased tenant, or live Microsoft service. Keep the simulation badge visible. Use fictional data only; never enter a real password, access token, API key, production configuration or customer record.

## Run and publish
- Daily practice: open the separately distributed `HimalOps-v7-standalone.html` directly in Chrome/Edge. It embeds all JavaScript and CSS.
- Source: keep `index.html`, `styles.css` and all nine `.js` files together. Open `index.html`, or serve the folder using `python -m http.server 8000` and browse to `http://localhost:8000/`.
- GitHub Pages: extract the source ZIP, upload the contents (not the enclosing folder) to a public repository, then Settings > Pages > Deploy from a branch > main > /(root). The website is static, with no server-side accounts or database. Each browser retains separate data in localStorage when allowed. Version 7 starts from a fresh storage key. Private browsing and restricted previews can disable persistence. Export/import JSON backups from Tenant settings as needed. Never commit a backup containing private data.
- The user reported there is no prior tenant data to preserve and that permission was obtained for the named second administrator. Both names represent fictional accounts in this simulation.

## Organization
HimalOps, `himalops.example` (reserved test domain), 31 preconfigured identities, 22 device records, fictional Microsoft 365 subscriptions. Khem Paneru (`khem.paneru@himalops.example`) and Aashis.panti (`aashis.panti@himalops.example`) are the primary Global Administrators. Switch the operator in the header. This is role-play, not an actual authentication system. Selected sensitive changes require the other administrator to approve in Change approvals; self-approval is blocked. Real Microsoft Intune Multi Admin Approval applies only to supported operations, and Entra does not have a universal two-admin change-approval mechanism. This is not a security boundary.

## V7 new workflows
| Workspace | Practice |
|---|---|
| Intune > Endpoint security > Endpoint Privilege Management | Create targeted exact-file-name elevation rules, approve/deny requests, test as standard user in Employee > Run with elevated access. EPM add-on assumed available. Local administrator elevation is reported as unmanaged. File hashing, certificate matching, real process elevation and full policy conflict resolution are not implemented. |
| Intune > Devices > Enrollment Status Page | Configure profile blocking, required apps, timeout; create assignments in Managed apps. Autopilot deployment status / Employee Device setup status lets you advance time, inject failure, retry and sync assigned apps. This is a simplified setup status model on enrolled Windows devices, not actual OOBE or a complete ESP engine. |
| Intune > Devices > Scripts and remediations | Create detection/remediation packages from supported device-posture templates. Run against assigned devices, examine exit code 0/1 and results, then sync to reevaluate compliance. Schedules are metadata only; no arbitrary script execution or background scheduler. |
| Intune > Tenant administration > Microsoft Tunnel Gateway / VPN profiles | Create sites, simulated servers, health and TLS states and mobile per-app profiles. Employee > Tunnel connection test checks assignments, platform, MDM/MAM, gateway health, certificate and simulated MFA. No Linux containers, DNS, VPN or actual traffic. Tunnel for MAM add-on assumed available. |
| Intune > Tenant administration > Roles / Scope tags | Create custom or predefined lab assignments. Intune access test applies scope groups and tags to read/sync/review permission evaluation. It does not impose delegated permissions on the main Global Administrator portal. |
| Entra > Protection > Session access test | Sign in through the existing sign-in simulator first, then advance lab clock, close simulated browser or re-evaluate session against current policy. Existing sessions can be revoked. This is a deterministic subset, not Microsoft's actual token/CAE behavior. |
| Automation > PowerShell console | 49 allowlisted cmdlet names; Get-Command, Get-Help; simple -Filter, -Top, Select-Object/Format-Table/Format-List/Measure-Object. Commands mutate the same tenant objects. No execution of real PowerShell, no live module loading, no authentication, no native shell. |
| Automation > Graph explorer | Local GET/POST/PATCH operations for selected directory, device and policy resources. JSON responses use simplified field names/shapes. No outbound calls. |

## First practice sequence
1. Microsoft 365 > Users > Active users: create a Finance employee and assign an available E3 seat. Check mailbox in Exchange.
2. Entra > Groups: add the employee to Finance. Configure CA for a compliant device with a pilot group. Request approval, switch to the other administrator, approve. Test via Sign-in simulator.
3. Employee > Company Portal: enroll a fictional device. Intune > Windows compliance policies / Settings catalog: configure posture requirements, approve, sync. Change firewall posture and investigate sign-in failure.
4. Configure an EPM support-approved rule and request elevation as the owner of a managed Windows device with standard-user privileges. Approve and retry. Configure an ESP policy and a required app assigned to that user group, then check setup status, inject failure, retry and sync.
5. Create a firewall remediation package; run detection/fix, then sync the device. Read results. Configure Tunnel site/server/profile and test healthy versus expired TLS. Configure scoped Intune role and check read/sync permissions.
6. Automation > PowerShell console: use the command reference's Load example button. Read directory users, inspect groups, update a test account, grant simulated mailbox delegation and review audit logs. Avoid testing destructive examples on primary admin accounts.

## PowerShell examples
```powershell
Get-MgUser -All | Select-Object DisplayName,UserPrincipalName,AccountEnabled
Get-MgUser -Filter "Department eq 'Finance'" | Measure-Object
Get-MgUser -UserId alex@himalops.example
Update-MgUser -UserId alex@himalops.example -AccountEnabled $false
Get-MgDeviceManagementManagedDevice -All
Get-MgIdentityConditionalAccessPolicy
Get-MgAuditLogSignIn -Top 10
Get-MgSubscribedSku
Get-EXOMailbox -Identity alex@himalops.example
Add-MailboxPermission -Identity alex@himalops.example -User jamie@himalops.example -AccessRights FullAccess
Get-MailboxPermission -Identity alex@himalops.example
```
Examples use fake IDs; actual Graph operations require proper modules, authentication, permissions, object IDs, valid password profiles and licenses. The local New-MgUser example intentionally omits the real password profile. License assignment supports a single plan only. Not all flags are supported and the emulator does not enforce actual OAuth scopes. Use official documentation before running commands against any actual tenant. No command in this simulator connects to Microsoft. 

## References (Microsoft Learn)
- Intune admin center walkthrough: https://learn.microsoft.com/en-us/intune/fundamentals/tutorial-admin-center-walkthrough
- EPM rules: https://learn.microsoft.com/intune/epm/create-elevation-rules
- EPM requests: https://learn.microsoft.com/en-us/intune/epm/manage-support-approvals
- ESP: https://learn.microsoft.com/en-us/mem/intune-service/enrollment/windows-enrollment-status
- Remediations: https://learn.microsoft.com/en-us/intune/device-management/tools/deploy-remediations
- Tunnel: https://learn.microsoft.com/en-us/intune/device-security/microsoft-tunnel/overview
- Scope tags: https://learn.microsoft.com/en-us/intune/intune-service/fundamentals/scope-tags
- Conditional Access session controls: https://learn.microsoft.com/entra/identity/conditional-access/concept-conditional-access-session
- Graph PowerShell: https://learn.microsoft.com/en-us/powershell/microsoftgraph/get-started
- License assignment: https://learn.microsoft.com/en-us/microsoft-365/enterprise/assign-licenses-to-user-accounts-with-microsoft-365-powershell
- Exchange permissions: https://learn.microsoft.com/en-us/exchange/recipients-in-exchange-online/manage-permissions-for-recipients

## Testing and limits
Node syntax check and Chromium interaction tests `tests/advanced.py`, `tests/workspace.py`, `tests/operations.py` passed (131 navigation entries). Tested new workflow outcomes and selected original workflows, not exhaustive combinations. Tests load application HTML directly because this runtime blocks navigation to localhost (`ERR_BLOCKED_BY_ADMINISTRATOR`). `tests/hosting.py` is provided for normal local environments; hosted reload/persistence was not verified here. Browser storage warning is intentional. Tests require Python Playwright and Chromium (default `/usr/bin/chromium`). Older test scripts are retained for reference but not all were rerun in V7.

Existing Microsoft 365, Entra, Intune, Exchange, Defender, Purview, SharePoint, Teams, Azure, AD, Automation, Employee workspaces retain their earlier simplified features. Actual Windows/macOS/iOS enrollment, live MFA, Exchange mail delivery, Microsoft Graph authentication, full Intune settings catalog, Azure resource creation, all real cmdlets and parameters, actual Microsoft Tunnel/CAE and all Microsoft services remain outside the scope. There is no backend, shared multi-admin login or cloud database. No public deployment has been performed. See PREVIOUS-RELEASES.md for prior feature details (superseded by this document when inconsistent).
