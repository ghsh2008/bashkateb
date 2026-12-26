// Amin (/a/): keeps the pages on the device so the program opens without internet. Network first; the saved copy only when the network fails.
const C = 'amin-v1';
self.addEventListener('install', (e) => { self.skipWaiting(); e.waitUntil(caches.open(C).then((c) => c.addAll(['/a/', '/a/cards.html', '/a/goods.html', '/a/logo.svg']).catch(() => {}))); });
self.addEventListener('activate', (e) => e.waitUntil(self.clients.claim()));
self.addEventListener('fetch', (e) => {
  const r = e.request;
  if (r.method !== 'GET') return;
  const u = new URL(r.url);
  if (u.origin === location.origin && u.pathname.startsWith('/a/')) {
    const key = u.origin + (u.pathname === '/a/index.html' ? '/a/' : u.pathname);
    e.respondWith(fetch(r).then((x) => { if (x.ok) { const cp = x.clone(); caches.open(C).then((c) => c.put(key, cp)); } return x; })
      .catch(() => caches.match(key).then((m) => m || Response.error())));
  } else if (u.hostname === 'fonts.googleapis.com' || u.hostname === 'fonts.gstatic.com') {
    e.respondWith(caches.match(r).then((m) => m || fetch(r).then((x) => { const cp = x.clone(); caches.open(C).then((c) => c.put(r, cp)); return x; })));
  }
});
