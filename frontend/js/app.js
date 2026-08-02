/**
 * Astro Aacharya — shared frontend utilities
 */

const API = {
  reports: "/api/reports",
  payments: "/api/payments",
  admin: "/api/admin",
};

function showAlert(el, message, type = "info") {
  el.className = `alert alert-${type}`;
  el.style.display = "block";
  el.textContent = message;
}
