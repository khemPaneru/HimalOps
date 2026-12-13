'use strict';
// Independent HimalOps account: never authenticate to Microsoft.
(() => {
  const cfg = window.HIMALOPS_CLOUD_CONFIG || {};
  const configured = /^https:\/\/[a-z0-9-]+\.supabase\.co$/.test(cfg.url || '') &&
    /^sb_publishable_[A-Za-z0-9_-]+$/.test(cfg.publishableKey || '');
  const guestSave = save;
  let client, owner = null, guest = null, revision = 0, lastSaved = '';
  let timer = null, running = null, conflict = false, busy = false;
  let message = configured ? 'Sign in to your independent HimalOps training account.' : 'Cloud mode is not connected yet. Guest mode remains available.';
  const trigger = document.createElement('button');
  trigger.type = 'button'; trigger.id = 'hcloud-trigger';
  trigger.className = 'hcloud-trigger'; trigger.textContent = 'Cloud account';
  document.querySelector('header').append(trigger);
  const dialog = document.createElement('dialog');
  dialog.className = 'hcloud-dialog';
  dialog.innerHTML = '<div class="hcloud-head"><h2>HimalOps account</h2><button type="button" data-hc="close" aria-label="Close">×</button></div><p>Independent training account. Not a Microsoft sign-in page. Never use your work credentials or real company data.</p><p id="hcloud-status" role="status"></p><form id="hcloud-login"><label for="hcloud-email">Email address</label><input id="hcloud-email" type="email" autocomplete="username" required><label for="hcloud-password">HimalOps password</label><input id="hcloud-password" type="password" autocomplete="current-password" required><label class="hcloud-check"><input id="hcloud-import" type="checkbox"> If this is my first sign-in, upload my current fictional browser tenant.</label><button type="submit" class="hcloud-primary">Sign in</button></form><div id="hcloud-actions" hidden><p id="hcloud-owner"></p><div class="hcloud-buttons"><button data-hc="sync" type="button">Sync now</button><button data-hc="reload" type="button">Load cloud version</button><button data-hc="signout" type="button">Sign out</button></div><p>Changes save automatically while signed in. If you have a conflict, export your current tenant from Tenant settings before loading the cloud version.</p></div><p class="hcloud-foot">Guest practice does not require an account. Sign in again after closing or reloading this page.</p>';
  document.body.append(dialog);
  const $h = s => dialog.querySelector(s);
  function paint() {
    trigger.textContent = owner ? (conflict ? 'Cloud: conflict' : message.startsWith('Saved') ? 'Cloud: saved' : 'Cloud account') : 'Cloud account';
    $h('#hcloud-status').textContent = message;
    $h('#hcloud-login').hidden = !!owner || !configured;
    $h('#hcloud-actions').hidden = !owner;
    $h('#hcloud-owner').textContent = owner ? 'Signed in: ' + (owner.email || 'training account') : '';
    for (const button of dialog.querySelectorAll('button')) button.disabled = busy;
  }
  function status(s) { message = s; paint(); }
  trigger.addEventListener('click', () => { paint(); if (!dialog.open) dialog.showModal(); });
  function close() { if (busy) return; $h('#hcloud-password').value = ''; dialog.close(); }
  async function getClient() {
    if (!configured) throw Error('Cloud mode has not been configured.');
    if (client) return client;
    if (!window.supabase?.createClient) {
      await new Promise((resolve, reject) => {
        const tag = document.createElement('script');
        tag.src = 'https://cdn.jsdelivr.net/npm/@supabase/supabase-js@2.120.0';
        tag.onload = resolve; tag.onerror = () => {tag.remove();reject(Error('Could not load cloud authentication.'));};
        document.head.append(tag);
      });
    }
    client = window.supabase.createClient(cfg.url, cfg.publishableKey, {
      auth: { persistSession: false, autoRefreshToken: true, detectSessionInUrl: false }
    });
    return client;
  }
  function validate(s) {
    if (!s || typeof s !== 'object') throw Error('Invalid tenant snapshot.');
    const sample = base();
    for (const k of Object.keys(sample)) {
      if (Array.isArray(sample[k]) ? !Array.isArray(s[k]) : !s[k] || typeof s[k] !== 'object') throw Error('Invalid tenant snapshot.');
    }
    return s;
  }
  async function readRow(uid) {
    const { data, error } = await client.from('himalops_tenants').select('snapshot,revision,updated_at').eq('owner_id', uid).maybeSingle();
    if (error) throw Error('Could not load the cloud tenant. Check the connection and database setup.');
    return data;
  }
  function refreshPortal() {
    closeDrawer();
    wsObject = null; wsTab = 'Overview'; query = '';
    portalGo('Microsoft 365');
  }
  function queue() {
    clearTimeout(timer);
    if (!owner || conflict) return;
    if (JSON.stringify(db) === lastSaved) return;
    status('Unsaved cloud changes.');
    timer = setTimeout(() => { flush().catch(() => {}); }, 800);
  }
  save = function () {
    if (!owner) return guestSave();
    if (typeof cloudSync === 'function') cloudSync();
    queue();
  };
  async function flush() {
    clearTimeout(timer);
    if (!owner) return true;
    if (conflict) return false;
    if (running) { await running; return !conflict && JSON.stringify(db) === lastSaved ? true : flush(); }
    const snapshot = JSON.stringify(db);
    if (snapshot === lastSaved) { status('Saved to cloud.'); return true; }
    if (new TextEncoder().encode(snapshot).length > 1900000) { status('Tenant is too large to sync. Export a backup.'); return false; }
    const uid = owner.id, expected = revision;
    running = (async () => {
      try {
        status('Saving to cloud…');
        const { data, error } = await client.from('himalops_tenants')
          .update({ snapshot: JSON.parse(snapshot), revision: expected + 1, updated_at: new Date().toISOString() })
          .eq('owner_id', uid).eq('revision', expected).select('revision').maybeSingle();
        if (error) { status('Cloud save failed. Changes remain in this tab; retry Sync now.'); return false; }
        if (!data) { conflict = true; status('Another device changed this tenant. Export your current work, then load the cloud version.'); return false; }
        revision = data.revision; lastSaved = snapshot; status('Saved to cloud.'); return true;
      } catch {
        status('Cloud save failed. Changes remain in this tab; retry Sync now.'); return false;
      }
    })();
    let ok;
    try { ok = await running; } finally { running = null; }
    if (ok && JSON.stringify(db) !== lastSaved) queue();
    return ok;
  }
  async function login() {
    if (busy || owner || !configured) return;
    const email = $h('#hcloud-email').value.trim(), password = $h('#hcloud-password').value;
    if (!email || !password) return status('Enter your HimalOps account email and password.');
    busy = true; paint();
    try {
      const c = await getClient();
      const { error } = await c.auth.signInWithPassword({ email, password });
      if (error) throw Error('Sign-in failed. Check your HimalOps account details.');
      const { data: verified, error: verifyError } = await c.auth.getUser();
      if (verifyError || !verified.user) throw Error('Could not verify the account.');
      const user = verified.user;
      let row = await readRow(user.id);
      if (!row) {
        if (!$h('#hcloud-import').checked) throw Error('No cloud tenant exists. Select the first-sign-in upload checkbox to initialize it with your fictional browser data.');
        const snapshot = JSON.parse(JSON.stringify(db));
        validate(snapshot);
        const { data, error: createError } = await c.from('himalops_tenants').insert({ owner_id: user.id, snapshot }).select('snapshot,revision,updated_at').single();
        if (createError) throw Error('Could not initialize the tenant. Another device may already have initialized it; sign in again.');
        row = data;
      }
      validate(row.snapshot);
      guest = db; owner = user; revision = row.revision; conflict = false;
      db = row.snapshot; lastSaved = JSON.stringify(db);
      status('Saved to cloud.'); refreshPortal(); queue();
    } catch (e) {
      if (!owner && client) await client.auth.signOut({scope:'local'}).catch(() => {});
      status(e.message || 'Unable to sign in.');
    } finally { $h('#hcloud-password').value = ''; busy = false; paint(); }
  }
  async function reload() {
    if (!owner || busy || !confirm('Load the cloud version? Any unsaved changes in this tab will be discarded. Export a backup first if needed.')) return;
    busy = true; paint(); clearTimeout(timer);
    try {
      if (running) await running;
      const row = await readRow(owner.id);
      if (!row) throw Error('Cloud tenant is missing.');
      validate(row.snapshot);
      db = row.snapshot; revision = row.revision; lastSaved = JSON.stringify(db); conflict = false;
      status('Saved to cloud.'); refreshPortal(); queue();
    } catch(e) { status(e.message || 'Could not load cloud data.'); }
    finally { busy = false; paint(); }
  }
  async function signout() {
    if (!owner || busy) return;
    busy = true; paint(); clearTimeout(timer);
    try {
      const ok = await flush();
      if ((!ok || JSON.stringify(db) !== lastSaved) && !confirm('Some changes are not saved. Sign out and discard them?')) return;
      clearTimeout(timer);
      const { error } = await client.auth.signOut({scope:'local'});
      if (error) throw Error('Sign-out failed. Try again.');
      owner = null; db = guest; guest = null; lastSaved = ''; revision = 0; conflict = false;
      status('Signed out. Your guest tenant is separate.'); refreshPortal();
    } catch(e) { status(e.message || 'Sign-out failed.'); }
    finally { busy = false; paint(); }
  }
  $h('#hcloud-login').addEventListener('submit', e => { e.preventDefault(); login(); });
  dialog.addEventListener('click', e => {
    const action = e.target.closest('[data-hc]')?.dataset.hc;
    if (action === 'close') close();
    if (action === 'sync' && !busy) flush();
    if (action === 'reload') reload();
    if (action === 'signout') signout();
  });
  dialog.addEventListener('cancel', e => { if (busy) e.preventDefault(); });
  dialog.addEventListener('close', () => { $h('#hcloud-password').value = ''; });
  window.addEventListener('beforeunload', e => {
    if (owner && JSON.stringify(db) !== lastSaved) { e.preventDefault(); e.returnValue = ''; }
  });
  paint();
})();
