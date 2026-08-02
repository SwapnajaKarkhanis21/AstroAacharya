/**
 * config.js — Environment-aware API base URL
 *
 * Web browser (localhost):  uses relative  /api  (no change needed)
 * Android emulator:         uses 10.0.2.2:8000  (emulator → PC localhost)
 * Real phone on WiFi:       uses your PC's LAN IP  e.g. 192.168.1.5:8000
 *
 * To switch for real-device testing, set ANDROID_LAN_IP below.
 */

(function () {
  var host = window.location.hostname;

  // ── Running inside Android WebView / Capacitor ────────────────────────────
  // Capacitor serves the app from a null origin or capacitor://localhost
  var isCapacitor =
    typeof window.Capacitor !== "undefined" ||
    host === "" ||
    host === "localhost" && window.location.protocol === "capacitor:";

  // Android emulator magic IP — maps to the host PC's 127.0.0.1
  var EMULATOR_URL = "http://10.0.2.2:8000";

  // ── CHANGE THIS to your PC's local IP when testing on a real phone ───────
  // Run  ipconfig  on Windows, look for IPv4 Address under your WiFi adapter.
  // Example: "192.168.1.5"
  var LAN_IP = "";   // leave empty to auto-use emulator URL

  // ── Web browser on same PC ─────────────────────────────────────────────────
  if (!isCapacitor) {
    // Normal browser — keep relative /api so nothing changes
    window.API_BASE_URL = "/api";
    return;
  }

  // ── Capacitor / Android ───────────────────────────────────────────────────
  if (LAN_IP) {
    window.API_BASE_URL = "http://" + LAN_IP + ":8000/api";
  } else {
    window.API_BASE_URL = EMULATOR_URL + "/api";
  }

  console.log("[Astro Aacharya] API_BASE_URL =", window.API_BASE_URL);
})();
