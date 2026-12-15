// Bashkateb ration-bread page (/r/): keeps the page itself on the device so it opens without internet.
// The data is not cached here (the page keeps its own last copy); only the page, the logo and the font files.
const C = 'bk-bread-v3';
const SHELL = ['/r/', '/r/index.html', '/assets/bashkateb-mark.svg', '/favicon.ico'];
self.addEventListener('install', (e) => { e.waitUntil(caches.open(C).then((c) => c.addAll(SHELL)).catch(() => {})); self.skipWaiting(); });
self.addEventListener('activate', (e) => { e.waitUntil(caches.keys().then((ks) => Promise.all(ks.filter((k) => k.startsWith('bk-bread-') && k !== C).map((k) => caches.delete(k)))).then(() => self.clients.claim())); });
self.addEventListener('fetch', (e) => {
  const u = new URL(e.request.url);
  if (e.request.method !== 'GET') return;
  if (u.hostname.endsWith('supabase.co')) return; // data always goes to the network; the page handles being offline
  const isPage = e.request.mode === 'navigate' && u.pathname.startsWith('/r');
  const isAsset = u.origin === location.origin || u.hostname.includes('fonts.g');
  if (!isPage && !isAsset) return;
  e.respondWith(
    fetch(e.request).then((r) => {
      if (r && (r.ok || r.type === 'opaque')) { const cp = r.clone(); caches.open(C).then((c) => c.put(isPage ? '/r/' : e.request, cp)).catch(() => {}); }
      return r;
    }).catch(() => caches.match(isPage ? '/r/' : e.request, { ignoreSearch: isPage }).then((m) => m || (isPage ? caches.match('/r/index.html') : undefined)))
  );
});
