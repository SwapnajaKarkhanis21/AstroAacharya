/**
 * Admin panel — payment verification, PDF generation, expert management
 */

let adminPassword = sessionStorage.getItem("admin_password") || "";

function headers() {
  return { "X-Admin-Password": adminPassword, "Content-Type": "application/json" };
}

async function apiGet(path) {
  const res = await fetch(path, { headers: headers() });
  if (res.status === 401) throw new Error("Invalid password");
  if (!res.ok) throw new Error("Request failed");
  return res.json();
}

async function apiPost(path, body = null) {
  const opts = { method: "POST", headers: headers() };
  if (body !== null) opts.body = JSON.stringify(body);
  const res = await fetch(path, opts);
  if (res.status === 401) throw new Error("Invalid password");
  if (!res.ok) {
    const err = await res.json().catch(() => ({}));
    throw new Error(err.detail || "Action failed");
  }
  return res.json();
}

async function apiDelete(path) {
  const res = await fetch(path, { method: "DELETE", headers: headers() });
  if (!res.ok) throw new Error("Delete failed");
  return res.json();
}

// ── Status helpers ──────────────────────────────────────────────────────────

function pillClass(status) {
  const map = {
    ready: "pill-green", verified: "pill-green",
    generating: "pill-blue", approved: "pill-blue",
    payment_submitted: "pill-orange", pending: "pill-orange",
    pending_payment: "pill-grey",
    rejected: "pill-red",
  };
  return map[status] || "pill-grey";
}

function fmtStatus(s) { return (s || "").replace(/_/g, " ").toUpperCase(); }

// ── Renderers ───────────────────────────────────────────────────────────────

function renderReports(data) {
  if (!data.length) return "<p style='color:var(--text-muted);padding:20px'>No reports found.</p>";
  let html = `<div style="overflow-x:auto"><table><thead><tr>
    <th>Code</th><th>Name</th><th>Type</th><th>Lang</th><th>Status</th><th>Payment</th><th>Created</th><th>Actions</th>
  </tr></thead><tbody>`;
  data.forEach(r => {
    const date = r.created_at ? r.created_at.split("T")[0] : "—";
    const typeLabel = { numerology: "🔢", astrology: "⭐", combined: "✦" }[r.report_type] || "✦";
    html += `<tr>
      <td><strong>${r.report_code}</strong></td>
      <td>${r.full_name}</td>
      <td>${typeLabel} ${r.report_type || "combined"}</td>
      <td><span class="status-pill pill-grey">${(r.language || 'en').toUpperCase()}</span></td>
      <td><span class="status-pill ${pillClass(r.status)}">${fmtStatus(r.status)}</span></td>
      <td>
        <span class="status-pill ${pillClass(r.payment_status)}">${fmtStatus(r.payment_status) || "—"}</span>
        ${r.screenshot ? `<a href="${r.screenshot}" target="_blank" style="margin-left:6px">📷</a>` : ""}
      </td>
      <td>${date}</td>
      <td>
        <button class="btn-sm btn-approve" onclick="approveReport(${r.id})">✓ Approve & PDF</button>
        ${r.status === "ready" ? `<a class="btn-sm" style="background:var(--purple);color:#fff;text-decoration:none;padding:6px 10px;border-radius:6px" href="/api/reports/download/${r.report_code}" target="_blank">⬇ PDF</a>` : ""}
      </td>
    </tr>`;
  });
  html += "</tbody></table></div>";
  return html;
}

function renderPayments(data) {
  if (!data.length) return "<p style='color:var(--text-muted);padding:20px'>No payments found.</p>";
  let html = `<div style="overflow-x:auto"><table><thead><tr>
    <th>ID</th><th>Code</th><th>Name</th><th>Amount</th><th>Status</th><th>Date</th><th>Actions</th>
  </tr></thead><tbody>`;
  data.forEach(p => {
    const date = p.created_at ? p.created_at.split("T")[0] : "—";
    html += `<tr>
      <td>${p.id}</td>
      <td>${p.report_code || "—"}</td>
      <td>${p.full_name}</td>
      <td>₹${p.amount}</td>
      <td><span class="status-pill ${pillClass(p.status)}">${fmtStatus(p.status)}</span></td>
      <td>${date}</td>
      <td>
        ${p.screenshot_path ? `<a href="${p.screenshot_path}" target="_blank" class="btn-sm" style="background:#555;color:#fff">View</a> ` : ""}
        <button class="btn-sm btn-approve" onclick="verifyPayment(${p.id})">✓ Verify</button>
        <button class="btn-sm btn-reject" onclick="rejectPayment(${p.id})">✗ Reject</button>
      </td>
    </tr>`;
  });
  html += "</tbody></table></div>";
  return html;
}

function renderUsers(data) {
  if (!data.length) return "<p style='color:var(--text-muted);padding:20px'>No users found.</p>";
  let html = `<div style="overflow-x:auto"><table><thead><tr>
    <th>Name</th><th>Email</th><th>Phone</th><th>DOB</th><th>Birth Place</th><th>Joined</th>
  </tr></thead><tbody>`;
  data.forEach(u => {
    const date = u.created_at ? u.created_at.split("T")[0] : "—";
    html += `<tr>
      <td>${u.full_name}</td>
      <td>${u.email || "—"}</td>
      <td>${u.phone || "—"}</td>
      <td>${u.date_of_birth}</td>
      <td>${u.birth_place}</td>
      <td>${date}</td>
    </tr>`;
  });
  html += "</tbody></table></div>";
  return html;
}

function renderExperts(data) {
  const createForm = `
    <div class="expert-form">
      <h3>➕ Add New Expert</h3>
      <div class="form-inline">
        <div class="form-group">
          <label>Username *</label>
          <input type="text" id="newUsername" placeholder="e.g. ravi_num" />
        </div>
        <div class="form-group">
          <label>Full Name *</label>
          <input type="text" id="newFullName" placeholder="Full name" />
        </div>
        <div class="form-group">
          <label>Email</label>
          <input type="email" id="newEmail" placeholder="email@example.com" />
        </div>
        <div class="form-group">
          <label>Password *</label>
          <input type="password" id="newPassword" placeholder="Set password" />
        </div>
        <div class="form-group">
          <label>Role *</label>
          <select id="newRole" style="width:100%;padding:14px 18px;border:2px solid #e8e0f0;border-radius:12px;font-family:inherit;font-size:1rem">
            <option value="numerologist">🔢 Numerologist</option>
            <option value="astrologist">⭐ Astrologist</option>
          </select>
        </div>
        <div class="form-group" style="display:flex;align-items:flex-end">
          <button class="btn btn-primary" style="width:100%;justify-content:center;padding:14px" onclick="createExpert()">
            Create Expert
          </button>
        </div>
      </div>
      <div id="expertAlert" class="alert" style="display:none;margin-top:12px"></div>
    </div>`;

  if (!data.length) return createForm + "<p style='color:var(--text-muted);padding:20px'>No experts yet.</p>";

  let html = createForm + `<div style="overflow-x:auto"><table><thead><tr>
    <th>Username</th><th>Full Name</th><th>Email</th><th>Role</th><th>Status</th><th>Last Login</th><th>Actions</th>
  </tr></thead><tbody>`;
  data.forEach(e => {
    const login = e.last_login ? e.last_login.split("T")[0] : "Never";
    const roleIcon = e.role === "numerologist" ? "🔢" : "⭐";
    html += `<tr>
      <td><strong>${e.username}</strong></td>
      <td>${e.full_name}</td>
      <td>${e.email || "—"}</td>
      <td>${roleIcon} ${e.role}</td>
      <td><span class="status-pill ${e.is_active ? 'pill-green' : 'pill-red'}">${e.is_active ? "Active" : "Inactive"}</span></td>
      <td>${login}</td>
      <td>
        <button class="btn-sm ${e.is_active ? 'btn-reject' : 'btn-approve'}" onclick="toggleExpert(${e.id})">
          ${e.is_active ? "Deactivate" : "Activate"}
        </button>
        <button class="btn-sm btn-reject" onclick="deleteExpert(${e.id}, '${e.username}')">Delete</button>
      </td>
    </tr>`;
  });
  html += "</tbody></table></div>";
  return html;
}

// ── Tab loader ───────────────────────────────────────────────────────────────

async function loadTab(tab, btn) {
  if (btn) {
    document.querySelectorAll(".tab-btn").forEach(b => b.classList.remove("active"));
    btn.classList.add("active");
  }
  const el = document.getElementById("tabContent");
  el.innerHTML = "<p style='color:var(--text-muted);padding:20px'>Loading...</p>";
  try {
    if (tab === "reports") {
      el.innerHTML = renderReports(await apiGet("/api/admin/reports"));
    } else if (tab === "payments") {
      el.innerHTML = renderPayments(await apiGet("/api/admin/payments"));
    } else if (tab === "users") {
      el.innerHTML = renderUsers(await apiGet("/api/admin/users"));
    } else if (tab === "experts") {
      el.innerHTML = renderExperts(await apiGet("/api/expert/list"));
    }
  } catch (e) {
    el.innerHTML = `<div class="alert alert-error">${e.message}</div>`;
  }
}

// ── Actions ──────────────────────────────────────────────────────────────────

window.approveReport = async (id, reportCode) => {
  if (!confirm("Approve and generate PDF?")) return;
  try {
    const data = await apiPost(`/api/admin/reports/${id}/approve`);
    if (data.status === "generating") {
      alert(`PDF generation started for ${data.report_code}.\nThis may take 1–2 minutes for Marathi/Hindi reports.\nThe page will refresh automatically when ready.`);
      // Poll until ready
      pollUntilReady(data.report_code);
    } else {
      alert(data.message || "Report approved and PDF generated.");
    }
    loadTab("reports");
  } catch (e) { alert(e.message); }
};

async function pollUntilReady(reportCode, attempts = 0) {
  if (attempts > 40) return; // stop after ~2 min
  await new Promise(r => setTimeout(r, 3000));
  try {
    const status = await apiGet(`/api/reports/status/${reportCode}`);
    if (status.status === "ready") {
      alert(`✅ PDF for ${reportCode} is ready! Click ⬇ PDF to download.`);
      loadTab("reports");
    } else if (status.status === "generating") {
      pollUntilReady(reportCode, attempts + 1);
    } else {
      loadTab("reports");
    }
  } catch (e) {
    // silently stop polling on error
  }
}

window.verifyPayment = async (id) => {
  try {
    await apiPost(`/api/admin/payments/${id}/verify`);
    loadTab("payments");
  } catch (e) { alert(e.message); }
};

window.rejectPayment = async (id) => {
  if (!confirm("Reject this payment?")) return;
  const note = prompt("Reason for rejection (optional):") || "";
  try {
    await apiPost(`/api/admin/payments/${id}/reject?note=${encodeURIComponent(note)}`);
    loadTab("payments");
  } catch (e) { alert(e.message); }
};

window.createExpert = async () => {
  const alertEl = document.getElementById("expertAlert");
  alertEl.style.display = "none";
  const body = {
    username: document.getElementById("newUsername").value.trim(),
    full_name: document.getElementById("newFullName").value.trim(),
    email: document.getElementById("newEmail").value.trim(),
    password: document.getElementById("newPassword").value,
    role: document.getElementById("newRole").value,
  };
  if (!body.username || !body.full_name || !body.password) {
    alertEl.className = "alert alert-error";
    alertEl.style.display = "block";
    alertEl.textContent = "Username, full name, and password are required.";
    return;
  }
  try {
    const data = await apiPost("/api/expert/create", body);
    alertEl.className = "alert alert-success";
    alertEl.style.display = "block";
    alertEl.textContent = data.message;
    setTimeout(() => loadTab("experts"), 1200);
  } catch (e) {
    alertEl.className = "alert alert-error";
    alertEl.style.display = "block";
    alertEl.textContent = e.message;
  }
};

window.toggleExpert = async (id) => {
  try {
    const data = await apiPost(`/api/expert/${id}/toggle`);
    loadTab("experts");
  } catch (e) { alert(e.message); }
};

window.deleteExpert = async (id, username) => {
  if (!confirm(`Delete expert "${username}"? This cannot be undone.`)) return;
  try {
    await apiDelete(`/api/expert/${id}`);
    loadTab("experts");
  } catch (e) { alert(e.message); }
};

// ── Login ────────────────────────────────────────────────────────────────────

function logout() {
  sessionStorage.removeItem("admin_password");
  adminPassword = "";
  document.getElementById("adminDashboard").style.display = "none";
  document.getElementById("loginPanel").style.display = "block";
  document.getElementById("logoutBtn").style.display = "none";
  document.getElementById("adminPassword").value = "";
}

document.getElementById("loginBtn").addEventListener("click", async () => {
  const alertEl = document.getElementById("loginAlert");
  alertEl.style.display = "none";
  adminPassword = document.getElementById("adminPassword").value;
  try {
    await apiGet("/api/admin/reports");
    sessionStorage.setItem("admin_password", adminPassword);
    document.getElementById("loginPanel").style.display = "none";
    document.getElementById("adminDashboard").style.display = "block";
    document.getElementById("logoutBtn").style.display = "inline-block";
    loadTab("reports");
  } catch {
    alertEl.className = "alert alert-error";
    alertEl.style.display = "block";
    alertEl.textContent = "Invalid admin password.";
  }
});

// Allow Enter key on password field
document.getElementById("adminPassword").addEventListener("keydown", (e) => {
  if (e.key === "Enter") document.getElementById("loginBtn").click();
});

// Auto-login if session has password
if (adminPassword) {
  document.getElementById("adminPassword").value = adminPassword;
  document.getElementById("loginBtn").click();
}
