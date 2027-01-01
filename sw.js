// OpenHead: immer zuerst das Netz, der Speicher springt nur ein, wenn es fehlt.
const CACHE = 'openhead-1';
// Nur die Oberfläche selbst: Seite, Schrift, Symbole, Kartenbibliothek. Keine Karten, Routen oder Sender.
const ours = url => url.startsWith(self.registration.scope) ||
  /^https:\/\/(cdn\.jsdelivr\.net|fonts\.googleapis\.com|fonts\.gstatic\.com)\//.test(url);

self.addEventListener('install', e => {
  e.waitUntil(caches.open(CACHE).then(c => c.add('./')));
  self.skipWaiting();
});
self.addEventListener('activate', e => e.waitUntil(self.clients.claim()));

// Beim ersten Besuch ist schon alles geladen, bevor dieser Worker läuft: nachträglich ablegen
self.addEventListener('message', e => e.waitUntil(caches.open(CACHE).then(async c => {
  for (const url of e.data.filter(ours)) {
    if (await c.match(url)) continue;
    try { await c.put(url, await fetch(url, url.includes('jsdelivr') ? { mode: 'no-cors' } : {})); } catch (err) {}
  }
})));

self.addEventListener('fetch', e => {
  const req = e.request;
  if (req.method !== 'GET' || !ours(req.url)) return;
  e.respondWith((async () => {
    const cache = await caches.open(CACHE);
    const saved = await cache.match(req, { ignoreSearch: req.mode === 'navigate' });
    const net = fetch(req).then(res => {
      if (res.ok || res.type === 'opaque') cache.put(req, res.clone());
      return res;
    });
    if (!saved) return net;
    // Bei schwachem Netz nicht ewig warten
    const slow = new Promise(done => setTimeout(() => done(saved), 4000));
    return Promise.race([net.catch(() => saved), slow]);
  })());
});
