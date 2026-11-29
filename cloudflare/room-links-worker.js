// GameZone room links: go.joingamezone.com/r/<room id>
// Facebook, LINE and Discord read the tags below to draw the preview card.
// People are sent straight on to the room inside the site.
const SB = "https://eqmwmzdpqhtsstnusqub.supabase.co";
const KEY = "sb_publishable_m-OUc5846sp8OiHqmytqyQ_KPpkd5cx";
const GAMES = { valorant: "Valorant", rov: "RoV", roblox: "Roblox" };
const esc = s => String(s ?? "").replace(/[&<>"']/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));

export default {
  async fetch(req) {
    const url = new URL(req.url);
    const m = url.pathname.match(/^\/r\/([0-9a-f-]{36})\/?$/);
    if (!m) return Response.redirect("https://joingamezone.com" + (url.pathname === "/" ? "/" : url.pathname) + url.search + url.hash, 302);
    const id = m[1], target = `https://joingamezone.com/#r-${id}`;
    let title = "GameZone – หาเพื่อนเล่นเกม Valorant, RoV, Roblox";
    let desc = "หาตี้ หาเพื่อนเล่นเกม จับคู่ตามแรงค์ ตำแหน่ง และนิสัย";
    let img = "https://joingamezone.com/og.png";
    try {
      const h = { apikey: KEY, Authorization: "Bearer " + KEY };
      const rows = await fetch(`${SB}/rest/v1/rooms?id=eq.${id}&select=title,mode,game,size,room_members(left_at)`, { headers: h }).then(r => r.json());
      const room = Array.isArray(rows) && rows[0];
      if (room) {
        const n = (room.room_members || []).filter(x => !x.left_at).length, g = GAMES[room.game] || room.game;
        title = `${room.title} · ${g}`;
        desc = `${g} · ${room.mode} · ${n}/${room.size} คน${n < room.size ? ` · ขาดอีก ${room.size - n} คน` : ""} — กดเข้าห้องได้เลยบน GameZone`;
        const card = `${SB}/storage/v1/object/public/room-cards/${id}.png`;
        const head = await fetch(card, { method: "HEAD" });
        if (head.ok) img = `${card}?v=${(head.headers.get("etag") || Date.now().toString()).replace(/\W/g, "").slice(0, 16)}`;
      }
    } catch (e) {}
    const html = `<!doctype html><html lang="th"><head><meta charset="utf-8">
<title>${esc(title)}</title>
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta property="og:type" content="website"><meta property="og:site_name" content="GameZone">
<meta property="og:url" content="${esc(url.origin + url.pathname)}">
<meta property="og:title" content="${esc(title)}"><meta property="og:description" content="${esc(desc)}">
<meta property="og:image" content="${esc(img)}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:image" content="${esc(img)}">
<script>location.replace(${JSON.stringify(target)})</script>
</head><body style="font-family:sans-serif;background:#F3EADB"><p><a href="${esc(target)}">เข้าห้องใน GameZone →</a></p></body></html>`;
    return new Response(html, { headers: { "content-type": "text/html; charset=utf-8", "cache-control": "public, max-age=60" } });
  }
};
