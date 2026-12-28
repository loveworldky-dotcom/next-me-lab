/* 매일 루틴 시간표 — 오프라인 캐시 Service Worker
   앱 껍데기(HTML·manifest·아이콘)만 캐시합니다. 체크 기록은 브라우저 localStorage에 있습니다. */
const CACHE_PREFIX = 'daily-timetable-';
const CACHE = CACHE_PREFIX + 'v1';
const ASSETS = [
  './',
  './index.html',
  './manifest.webmanifest',
  './icon-192.png',
  './icon-512.png'
];

self.addEventListener('install', (event) => {
  event.waitUntil(
    caches.open(CACHE)
      .then((cache) => cache.addAll(ASSETS))
      .then(() => self.skipWaiting())
  );
});

self.addEventListener('activate', (event) => {
  event.waitUntil(
    caches.keys()
      .then((keys) => Promise.all(
        keys
          .filter((k) => k.startsWith(CACHE_PREFIX) && k !== CACHE)
          .map((k) => caches.delete(k))
      ))
      .then(() => self.clients.claim())
  );
});

self.addEventListener('fetch', (event) => {
  const req = event.request;
  if (req.method !== 'GET') return;

  const url = new URL(req.url);
  if (url.origin !== self.location.origin) return; // 외부 요청은 그대로 통과
  // 이 시간표 폴더(scope) 밖 요청 — 예: 루트 앱(/) — 은 건드리지 않음
  if (!url.pathname.startsWith(new URL(self.registration.scope).pathname)) return;

  if (req.mode === 'navigate') {
    const target = './index.html';
    event.respondWith(
      fetch(req)
        .then((res) => {
          const copy = res.clone();
          caches.open(CACHE).then((cache) => cache.put(target, copy));
          return res;
        })
        .catch(() => caches.match(target).then((hit) => hit || caches.match('./')))
    );
    return;
  }

  // stale-while-revalidate: 캐시 응답을 먼저 주고, 백그라운드에서 새 응답으로 갱신
  event.respondWith(
    caches.open(CACHE).then((cache) =>
      cache.match(req).then((hit) => {
        const network = fetch(req)
          .then((res) => {
            if (res && res.ok) cache.put(req, res.clone());
            return res;
          })
          .catch(() => hit);
        return hit || network;
      })
    )
  );
});
