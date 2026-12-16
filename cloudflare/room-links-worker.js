// GameZone share links on go.joingamezone.com
//   /r/<room id>      → a room
//   /h/<username>     → a game buddy's hire card
// Facebook, LINE and Discord read the tags below to draw the preview card.
// People are sent straight on to the page inside the site.
const SB = "https://eqmwmzdpqhtsstnusqub.supabase.co";
const KEY = "sb_publishable_m-OUc5846sp8OiHqmytqyQ_KPpkd5cx";
const GAMES = { valorant: "Valorant", cs2: "CS2", rov: "RoV", mlbb: "Mobile Legends", roblox: "Roblox", pubg: "PUBG", apex: "Apex Legends", lol: "League of Legends", dota2: "Dota 2" };
const esc = s => String(s ?? "").replace(/[&<>"']/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
const H = { apikey: KEY, Authorization: "Bearer " + KEY };

async function cardImage(bucket, name) {
  const card = `${SB}/storage/v1/object/public/${bucket}/${name}.png`;
  const head = await fetch(card, { method: "HEAD" });
  return head.ok ? `${card}?v=${(head.headers.get("etag") || Date.now().toString()).replace(/\W/g, "").slice(0, 16)}` : "";
}

function page({ url, title, desc, img, target, label }) {
  const html = `<!doctype html><html lang="th"><head><meta charset="utf-8">
<title>${esc(title)}</title>
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta property="og:type" content="website"><meta property="og:site_name" content="GameZone">
<meta property="og:url" content="${esc(url.origin + url.pathname)}">
<meta property="og:title" content="${esc(title)}"><meta property="og:description" content="${esc(desc)}">
<meta property="og:image" content="${esc(img)}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:image" content="${esc(img)}">
<script>location.replace(${JSON.stringify(target)})</script>
</head><body style="font-family:sans-serif;background:#F3EADB"><p><a href="${esc(target)}">${esc(label)}</a></p></body></html>`;
  return new Response(html, { headers: { "content-type": "text/html; charset=utf-8", "cache-control": "public, max-age=60" } });
}

async function room(url, id) {
  const target = `https://joingamezone.com/#r-${id}`;
  let title = "GameZone – หาเพื่อนเล่นเกม Valorant, CS2, RoV, MLBB, Roblox";
  let desc = "หาตี้ หาเพื่อนเล่นเกม จับคู่ตามแรงค์ ตำแหน่ง และนิสัย";
  let img = "https://joingamezone.com/og.png";
  try {
    const rows = await fetch(`${SB}/rest/v1/rooms?id=eq.${id}&select=title,mode,game,size,room_members(left_at)`, { headers: H }).then(r => r.json());
    const r = Array.isArray(rows) && rows[0];
    if (r) {
      const n = (r.room_members || []).filter(x => !x.left_at).length, g = GAMES[r.game] || r.game;
      title = `${r.title} · ${g}`;
      desc = `${g} · ${r.mode} · ${n}/${r.size} คน${n < r.size ? ` · ขาดอีก ${r.size - n} คน` : ""} — กดเข้าห้องได้เลยบน GameZone`;
      img = (await cardImage("room-cards", id)) || img;
    }
  } catch (e) {}
  return page({ url, title, desc, img, target, label: "เข้าห้องใน GameZone →" });
}

async function hire(url, name) {
  let target = "https://joingamezone.com/#hire";
  let title = "จ้างเพื่อนเล่นเกม | GameZone";
  let desc = "หาเพื่อนเล่นเกม จ้างคนเล่นด้วย Valorant, CS2, RoV, MLBB, Roblox บน GameZone";
  let img = "https://joingamezone.com/og.png";
  try {
    const ps = await fetch(`${SB}/rest/v1/profiles?username=eq.${encodeURIComponent(name)}&select=id,username,display_name`, { headers: H }).then(r => r.json());
    const p = Array.isArray(ps) && ps[0];
    if (p) {
      target = `https://joingamezone.com/#u-${encodeURIComponent(p.username)}`;
      const cs = await fetch(`${SB}/rest/v1/companions?user_id=eq.${p.id}&status=eq.approved&select=headline,price,unit,games`, { headers: H }).then(r => r.json());
      const c = Array.isArray(cs) && cs[0];
      if (c) {
        const g = (c.games || []).map(k => GAMES[k] || k).join(", ");
        title = `${p.display_name || p.username} รับจ้างเล่น ${g} · ฿${c.price}/${c.unit === "game" ? "เกม" : "ชั่วโมง"}`;
        desc = `${c.headline} — กดดูโปรไฟล์และจ้างเล่นได้เลยบน GameZone`;
        img = (await cardImage("hire-cards", p.id)) || img;
      } else {
        title = `${p.display_name || p.username} | GameZone`;
      }
    }
  } catch (e) {}
  return page({ url, title, desc, img, target, label: "ดูโปรไฟล์ใน GameZone →" });
}

export default {
  async fetch(req) {
    const url = new URL(req.url);
    const r = url.pathname.match(/^\/r\/([0-9a-f-]{36})\/?$/);
    if (r) return room(url, r[1]);
    const h = url.pathname.match(/^\/h\/([^/]{1,40})\/?$/);
    if (h) { let n = h[1]; try { n = decodeURIComponent(n); } catch (e) {} return hire(url, n); }
    return Response.redirect("https://joingamezone.com" + (url.pathname === "/" ? "/" : url.pathname) + url.search + url.hash, 302);
  }
};
