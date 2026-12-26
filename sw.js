/* مرشد المعلم — service worker
   يخزّن التطبيق على التليفون أول مرة يفتح بالنت، وبعد كده يفتح أوفلاين. */
var CACHE = 'morshed-v982-r2';
var ASSETS = [
  './',
  './index.html',
  './manifest.json',
  './splash/splash_flat.mp4',
  './fonts/baloo-bhaijaan-2.woff2','./fonts/tajawal-300.woff2','./fonts/tajawal-500.woff2',
  './fonts/tajawal-700.woff2',
  './icons/app-icon-192-v2.png',
  './icons/app-icon-512-v2.png',
  './icons/app-icon-maskable-192-v2.png',
  './icons/app-icon-maskable-512-v2.png',
  './icons/icon-192.png',
  './icons/icon-512.png',
  './icons/icon-maskable-192.png',
  './icons/icon-maskable-512.png',
  './icons/apple-touch-icon-180.png',
  './sfx/page.mp3',
  './icons/mark.png',
  './icons/person-mark-192.png',
  './icons/person-only-256.png',
  './icons/app-icon-192.png',
  './icons/app-icon-512.png',
  './icons/app-icon-maskable-192.png',
  './icons/app-icon-maskable-512.png',
  './prep/models/m-olive.jpg',
  './prep/models/m-sandy.jpg',
  './prep/models/c-peach.jpg',
  './prep/models/c-blue.jpg',
  './prep/models/c-rose.jpg',
  './prep/models/c-gold.jpg',
  './prep/models/c-lilac.jpg',
  './prep/ar-mubtada.jpg'
];

self.addEventListener('install', function (e) {
  e.waitUntil(
    caches.open(CACHE)
      .then(function (c) { return c.addAll(ASSETS); })
      .then(function () { return self.skipWaiting(); })
  );
});

self.addEventListener('activate', function (e) {
  e.waitUntil(
    caches.keys()
      .then(function (keys) {
        return Promise.all(keys.map(function (k) {
          return k === CACHE ? null : caches.delete(k);
        }));
      })
      .then(function () { return self.clients.claim(); })
  );
});

self.addEventListener('fetch', function (e) {
  var req = e.request;
  if (req.method !== 'GET') return;

  var url;
  try { url = new URL(req.url); } catch (err) { return; }
  if (url.origin !== self.location.origin) return;
  /* ملفات الكتب الكبيرة: من الشبكة مباشرة، من غير كاش */
  if (url.pathname.indexOf('/books/') !== -1) return;
  /* شاشة الشهادة اتشالت: ممنوع تتخزن في الكاش بأي شكل */
  if (url.pathname.indexOf('shahada') !== -1) return;

  e.respondWith((async function () {
    var cache = await caches.open(CACHE);
    var hit = await cache.match(req, { ignoreSearch: true });

    /* الشبكة الأول: أي تعديل جديد يظهر على طول.
       لو النت بطيء أكتر من ٢.٥ ثانية نعرض المحفوظ، والتحديث يكمل في الخلفية. */
    var net = fetch(req).then(function (res) {
      if (res && res.status === 200 && res.type === 'basic') {
        cache.put(req, res.clone());
      }
      return res;
    }).catch(function () { return null; });

    /* صفحات HTML: من الشبكة دايماً لو النت شغال، والكاش للطوارئ بس —
       عشان أي تعديل في صفحة يظهر على طول من غير ما يعلق على نسخة قديمة. */
    var isDoc = (req.mode === 'navigate') || (req.destination === 'document') || /\.html$/.test(url.pathname);
    if (hit && isDoc) {
      var freshDoc = await net;
      return freshDoc || hit;
    }
    if (hit) {
      var fresh = await Promise.race([net, new Promise(function (r) { setTimeout(function () { r(null); }, 2500); })]);
      return fresh || hit;
    }

    var fresh2 = await net;
    if (fresh2) return fresh2;

    var fallback = await cache.match('./index.html', { ignoreSearch: true });
    if (fallback) return fallback;

    return new Response('أوفلاين — افتح التطبيق مرة واحدة بالنت الأول.', {
      status: 503,
      headers: { 'Content-Type': 'text/plain; charset=utf-8' }
    });
  })());
});
