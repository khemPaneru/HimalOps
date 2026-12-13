-- Run once in a NEW Supabase project owned by the HimalOps operator.
-- One private, size-limited simulated tenant per authenticated user.
begin;
create table public.himalops_tenants (
  owner_id uuid primary key references auth.users(id) on delete cascade,
  snapshot jsonb not null check (
    jsonb_typeof(snapshot) = 'object'
    and octet_length(snapshot::text) <= 2097152
  ),
  revision integer not null default 1 check (revision > 0),
  updated_at timestamptz not null default now()
);
alter table public.himalops_tenants enable row level security;
revoke all on public.himalops_tenants from public, anon, authenticated;
grant select, insert, update on public.himalops_tenants to authenticated;
create policy "Read own simulated tenant"
  on public.himalops_tenants for select to authenticated
  using ((select auth.uid()) = owner_id);
create policy "Create own simulated tenant"
  on public.himalops_tenants for insert to authenticated
  with check ((select auth.uid()) = owner_id);
create policy "Update own simulated tenant"
  on public.himalops_tenants for update to authenticated
  using ((select auth.uid()) = owner_id)
  with check ((select auth.uid()) = owner_id);
commit;
