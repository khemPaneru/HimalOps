# Cloud account preview — setup and test plan

The configured cloud pilot is served at /HimalOps/cloud-preview.html on GitHub Pages. The normal index.html and browser-only guest mode remain unchanged. Live sign-in, RLS isolation and cross-device behavior require verification.

1. Create a Supabase project on the Free plan using a personal account. Do not share the database password.
2. Run `supabase/schema.sql` once in its SQL Editor (new project). Inspect the RLS policies and grants.
3. In Authentication, disable public signups and anonymous sign-ins for the first pilot. Create your own confirmed test user using Authentication > Users. Use a unique personal training password, never a work password. Public registration/recovery requires a separately reviewed email or OAuth setup; the built-in email service has limits.
4. Copy the project URL (https://PROJECT.supabase.co) and **publishable** key (sb_publishable_...) into cloud-config.js. Never commit a secret key, service-role key, database password or access token.
5. Serve the branch from a local HTTP server or preview deployment over HTTPS. Sign in via the independent HimalOps account button. On first login choose to upload your fictional local tenant. On other devices the saved snapshot loads automatically. Guest data is separate. The account session is in memory; closing/reloading the tab requires login again. Auto-save is debounced; check the status before closing. A conflict never overwrites a newer revision; export a backup and explicitly load the cloud version.
6. Before merging: test with two distinct confirmed users. Verify unauthenticated access is denied, account A cannot read/insert/update account B's row, both can access their own row, one account can recover its state in another browser, simultaneous edits produce a conflict, network errors retain unsaved data in the tab, and sign-out restores only guest state. Verify original administration workflows still work.
7. Only merge after the tests pass. Use fictional data only. This is not a Microsoft tenant or a production IAM/security boundary. Project owners can access database contents. The underlying application is a training simulation; the named in-lab Global Administrators are not actual login accounts or shared cloud tenant members. Shared multi-user administration requires a different membership and authorization model.

SQL schema and JS are an initial integration; no real backend or browser integration tests have been run yet. Dashboard layout preferences remain browser-local. Free projects may pause after inactivity; database backups are the operator's responsibility.

References:
- https://supabase.com/docs/guides/database/postgres/row-level-security
- https://supabase.com/docs/guides/database/secure-data
- https://supabase.com/docs/reference/javascript/auth-signinwithpassword
- https://supabase.com/docs/guides/auth/auth-smtp

## Pilot test

Sign in from a personal device using the account created in Supabase. Check the first-sign-in upload box only for fictional practice data. Create a fictional user, confirm Cloud: saved, sign out, then sign in again in a separate browser. Do not enter employer data or credentials. The pilot is not a production-ready security boundary. The session is in memory; no password is committed. A CDN-hosted, pinned Supabase JS dependency loads at sign-in. Dashboard display preferences remain local. Do not promote the pilot to the default home page until live authentication, data isolation and conflict tests pass.
