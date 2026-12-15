/* Aevora 離線快取（v0.66.80；v0.72.6 主頁不吃瀏覽器的 10 分鐘暫存，關掉重開就一定拿到最新版）
   - 遊戲主頁 index.html：先上網拿最新版，沒網路才用手機裡存的
   - 音樂檔（audio/）：下載過一次就用手機裡的，不再重複下載（換音檔請用新檔名）
   - 圖片、字型：先用手機裡存的（很快），同時在背景偷偷檢查有沒有新版
   - 登入、雲端存檔（Firebase / Google）一律不經過這裡 */
const C='aevora-v1';
self.addEventListener('install',e=>self.skipWaiting());
self.addEventListener('activate',e=>e.waitUntil((async()=>{const ks=await caches.keys();await Promise.all(ks.filter(k=>k!==C).map(k=>caches.delete(k)));await self.clients.claim()})()));
self.addEventListener('fetch',e=>{const r=e.request;if(r.method!=='GET')return;const u=new URL(r.url);
  const same=u.origin===location.origin,font=/^fonts\.(googleapis|gstatic)\.com$/.test(u.hostname);
  if(!same&&!font)return;
  if(same&&(r.mode==='navigate'||/\.html?$|\/$/.test(u.pathname)||u.pathname.endsWith('sw.js'))){
    e.respondWith(fetch(r,{cache:'no-store'}).then(res=>{if(res.ok){const cp=res.clone();caches.open(C).then(c=>c.put(r,cp))}return res}).catch(()=>caches.match(r).then(m=>m||caches.match('./index.html'))));return}
  if(same&&u.pathname.includes('/audio/')){e.respondWith(caches.open(C).then(async c=>{const m=await c.match(r);if(m)return m;const res=await fetch(r);if(res.ok&&res.status===200)c.put(r,res.clone());return res}));return}
  e.respondWith(caches.open(C).then(async c=>{const m=await c.match(r,{ignoreSearch:same&&u.search.startsWith('?r=')});
    const net=fetch(r).then(res=>{if(res.ok||res.type==='opaque')c.put(r,res.clone());return res}).catch(()=>m);
    if(m){e.waitUntil(net.catch(()=>{}));return m}return net}))});
