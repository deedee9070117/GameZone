// GameZone for Windows: a window onto joingamezone.com that keeps you logged in, lives in the tray like Discord,
// and opens links to other sites in the normal browser.
const { app, BrowserWindow, shell, Tray, Menu, session, nativeImage, ipcMain } = require("electron");
const path = require("path"), fs = require("fs");

const HOME = "https://joingamezone.com/";
const OWN = new Set(["joingamezone.com", "www.joingamezone.com", "go.joingamezone.com"]);
const ICON = path.join(__dirname, "build", "icon.png");
let win = null, tray = null, quitting = false;

if (!app.requestSingleInstanceLock()) { app.quit(); }
app.setAppUserModelId("com.joingamezone.desktop");

const isOwn = u => { try { const x = new URL(u); return x.protocol === "https:" && OWN.has(x.hostname); } catch (_) { return false; } };
const stateFile = () => path.join(app.getPath("userData"), "window.json");
function loadState() { try { return JSON.parse(fs.readFileSync(stateFile(), "utf8")); } catch (_) { return { width: 1280, height: 820 }; } }
function saveState() { if (!win || win.isMinimized()) return; try { fs.writeFileSync(stateFile(), JSON.stringify({ ...win.getNormalBounds(), max: win.isMaximized() })); } catch (_) {} }

function show(url) {
  if (!win) return createWindow(url);
  if (url) win.loadURL(url);
  if (win.isMinimized()) win.restore();
  win.show(); win.focus();
}

function createWindow(url) {
  const st = loadState();
  win = new BrowserWindow({
    x: st.x, y: st.y, width: st.width || 1280, height: st.height || 820, minWidth: 380, minHeight: 560,
    title: "GameZone", icon: ICON, backgroundColor: "#F3EADB", autoHideMenuBar: true, show: false,
    webPreferences: { preload: path.join(__dirname, "preload.js"), contextIsolation: true, sandbox: true, spellcheck: false }
  });
  win.removeMenu();
  if (st.max) win.maximize();
  win.once("ready-to-show", () => win.show());
  win.webContents.setUserAgent(win.webContents.getUserAgent().replace(/Electron\/\S+\s?/, "").replace(/gamezone-desktop\/\S+\s?/i, "") + " GameZoneDesktop/" + app.getVersion());
  win.webContents.setWindowOpenHandler(({ url }) => {
    if (isOwn(url)) { win.loadURL(url); return { action: "deny" }; }
    if (/^https?:/.test(url)) shell.openExternal(url);
    return { action: "deny" };
  });
  win.webContents.on("will-navigate", (e, url) => { if (!isOwn(url) && !url.startsWith("file:")) { e.preventDefault(); if (/^https?:/.test(url)) shell.openExternal(url); } });
  win.webContents.on("did-fail-load", (e, code, desc, url, main) => { if (main && code !== -3) win.loadFile(path.join(__dirname, "offline.html")); });
  win.on("close", e => { saveState(); if (!quitting) { e.preventDefault(); win.hide(); } });
  win.on("page-title-updated", e => e.preventDefault());
  win.loadURL(url || HOME);
}

function createTray() {
  tray = new Tray(nativeImage.createFromPath(ICON).resize({ width: 16, height: 16 }));
  tray.setToolTip("GameZone");
  tray.setContextMenu(Menu.buildFromTemplate([
    { label: "Open GameZone", click: () => show() },
    { label: "Quick match", click: () => show(HOME + "#quick") },
    { label: "Rooms", click: () => show(HOME + "#rooms") },
    { type: "separator" },
    { label: "Quit", click: () => { quitting = true; app.quit(); } }
  ]));
  tray.on("click", () => show());
}

app.on("second-instance", () => show());
ipcMain.on("gz-show", () => show());
app.on("before-quit", () => { quitting = true; });
app.whenReady().then(() => {
  // Voice chat needs the microphone; the site also uses notifications and the clipboard (share links).
  const allow = new Set(["media", "notifications", "clipboard-sanitized-write", "fullscreen", "pointerLock"]);
  session.defaultSession.setPermissionRequestHandler((wc, perm, cb, details) => cb(allow.has(perm) && isOwn(details.requestingUrl || wc.getURL())));
  session.defaultSession.setPermissionCheckHandler((wc, perm, origin) => allow.has(perm) && isOwn(origin));
  createWindow();
  createTray();
});
app.on("window-all-closed", e => { /* stay in the tray */ });
