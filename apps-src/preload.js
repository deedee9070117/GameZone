// Lets the site know it is running inside the Windows app, and lets a notification click bring the window back from the tray.
const { contextBridge, ipcRenderer } = require("electron");
contextBridge.exposeInMainWorld("gzDesktop", { platform: process.platform, show: () => ipcRenderer.send("gz-show") });
