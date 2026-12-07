<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>SECURE NET - StockGuard AI</title>
  <style>
    :root {
      --bg: #0B1220;
      --card: #111827;
      --border: #1E293B;
      --blue: #00B4D8;
      --green: #22C55E;
      --red: #EF4444;
      --text: #F8FAFC;
      --muted: #94A3B8;
    }
    * { box-sizing: border-box; margin: 0; padding: 0; font-family: system-ui, -apple-system, sans-serif; }
    body { background: var(--bg); color: var(--text); padding: 20px; }
    .wrap { max-width: 1000px; margin: 0 auto; }
    .top { display: flex; justify-content: space-between; align-items: center; padding-bottom: 14px; margin-bottom: 20px; border-bottom: 1px solid var(--border); flex-wrap: wrap; gap: 10px; }
    .logo { font-size: 20px; font-weight: 700; color: var(--blue); }
    .card { background: var(--card); border: 1px solid var(--border); border-radius: 10px; padding: 18px; margin-bottom: 18px; }
    h2 { font-size: 17px; color: var(--blue); margin-bottom: 12px; }
    .grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(280px, 1fr)); gap: 18px; }
    input, button { width: 100%; padding: 10px 12px; margin-bottom: 10px; border-radius: 6px; border: 1px solid #334155; background: #0F172A; color: var(--text); font-size: 14px; }
    button { background: var(--blue); color: #05080F; font-weight: 700; border: none; cursor: pointer; }
    button:hover { opacity: 0.92; }
    .btn-del { background: var(--red); color: #fff; width: auto; padding: 6px 12px; margin: 0; }
    .btn-wa { display: inline-block; margin-top: 10px; padding: 9px 14px; border-radius: 6px; background: #25D366; color: #05080F; font-weight: 700; text-decoration: none; font-size: 13px; }
    .alert-banner { display: none; background: rgba(239, 68, 68, 0.14); border: 1px solid var(--red); border-radius: 10px; padding: 15px; margin-bottom: 18px; }
    table { width: 100%; border-collapse: collapse; margin-top: 8px; }
    th, td { text-align: left; padding: 10px; border-bottom: 1px solid var(--border); font-size: 14px; }
    th { color: var(--muted); }
    .log-box { background: #0F172A; border-left: 3px solid var(--red); padding: 9px 12px; border-radius: 4px; margin-bottom: 8px; font-size: 13px; }
    .pill { padding: 4px 10px; border-radius: 999px; font-size: 11px; font-weight: 700; }
    .pill-admin { background: rgba(34, 197, 94, 0.18); color: var(--green); border: 1px solid var(--green); }
    .pill-staff { background: rgba(239, 68, 68, 0.18); color: var(--red); border: 1px solid var(--red); }
    .hidden { display: none; }
  </style>
</head>
<body>
  <div class="wrap">
    <div class="top">
      <div class="logo">SECURE NET | StockGuard AI</div>
      <div id="statusBadge" style="font-size:13px; color:var(--muted);">Logged Out</div>
    </div>

    <div id="alertBox" class="alert-banner">
      <div style="color:var(--red); font-weight:700;">SECURITY ALERT TRIGGERED</div>
      <div id="alertDetail" style="margin-top:6px; font-size:14px;"></div>
      <div style="margin-top:6px; font-size:12px; color:var(--muted);">
        Alert Target: <b>raiattiq25@gmail.com</b> &amp; <b>03241700913</b>
      </div>
      <a id="waLink" href="#" target="_blank" rel="noopener noreferrer" class="btn-wa">
        Send Alert to 03241700913 (WhatsApp)
      </a>
    </div>

    <div id="loginBox" class="card" style="max-width:420px; margin:30px auto;">
      <h2>Sign In</h2>
      <p style="font-size:12px; color:var(--muted); margin-bottom:12px;">
        Admin: <b>admin123</b> | Staff: <b>staff123</b> (3 wrong passwords lock login &amp; trigger alert)
      </p>
      <input id="userInput" type="text" placeholder="Username (e.g. Attiq)" />
      <input id="passInput" type="password" placeholder="Password" />
      <button type="button" onclick="login()">Login</button>
      <div id="loginMsg" style="color:var(--red); font-size:13px; min-height:18px;"></div>
    </div>

    <div id="appBox" class="hidden">
      <div class="grid">
        <div class="card">
          <h2>Add Stock</h2>
          <input id="nameInput" type="text" placeholder="Item Name (e.g. Firewall Appliance)" />
          <input id="qtyInput" type="number" placeholder="Quantity" />
          <button type="button" onclick="addItem()">Save Item</button>
        </div>

        <div class="card">
          <h2>Security Events Log</h2>
          <div id="logsList">
            <div style="color:var(--muted); font-size:13px;">No violations recorded yet.</div>
          </div>
        </div>
      </div>

      <div class="card">
        <div style="display:flex; justify-content:space-between; align-items:center; gap:10px;">
          <h2 style="margin:0;">Inventory</h2>
          <button type="button" onclick="logout()" style="width:auto; background:#334155; color:#fff; margin:0;">Logout</button>
        </div>
        <table>
          <thead>
            <tr>
              <th>Item</th>
              <th>Qty</th>
              <th>State</th>
              <th>Action</th>
            </tr>
          </thead>
          <tbody id="invBody"></tbody>
        </table>
      </div>
    </div>
  </div>

  <script>
    const ALERT_EMAIL = "raiattiq25@gmail.com";
    const ALERT_PHONE = "923241700913";

    // Optional EmailJS config (fill if configured on emailjs.com)
    const EMAILJS_PUBLIC_KEY = "";
    const EMAILJS_SERVICE_ID = "";
    const EMAILJS_TEMPLATE_ID = "";

    let currentUser = null;
    let currentRole = null;
    let wrongCount = 0;
    let lockedOut = false;

    let inventory = [
      { name: "Cisco Managed Switch", qty: 12 },
      { name: "YubiKey Hardware Token", qty: 4 },
      { name: "Rack Server Node", qty: 9 }
    ];

    function sendAlert(eventType, actor, info) {
      const now = new Date().toLocaleString();
      const summary = `${eventType} — ${info} (User: ${actor})`;

      document.getElementById("alertDetail").textContent = summary;
      document.getElementById("alertBox").style.display = "block";

      const waText = encodeURIComponent(
        `[SECURE NET ALERT]\nEvent: ${eventType}\nUser: ${actor}\nDetails: ${info}\nTime: ${now}\nEmail: ${ALERT_EMAIL}`
      );
      document.getElementById("waLink").href = `https://wa.me/${ALERT_PHONE}?text=${waText}`;

      const logsList = document.getElementById("logsList");
      if (logsList.textContent.includes("No violations recorded")) {
        logsList.innerHTML = "";
      }
      const row = document.createElement("div");
      row.className = "log-box";
      row.innerHTML = `<strong>[${now}] ${eventType}</strong><br>User: ${actor} | ${info}`;
      logsList.prepend(row);

      if (EMAILJS_PUBLIC_KEY && EMAILJS_SERVICE_ID && EMAILJS_TEMPLATE_ID && window.emailjs) {
        try {
          window.emailjs.send(EMAILJS_SERVICE_ID, EMAILJS_TEMPLATE_ID, {
            to_email: ALERT_EMAIL,
            alert_type: eventType,
            user_name: actor,
            details: info,
            time: now
          });
        } catch (e) {
          console.error("Email send failed:", e);
        }
      }
    }

    function login() {
      const msg = document.getElementById("loginMsg");
      if (lockedOut) {
        msg.textContent = "Locked due to repeated failed logins. Alert sent.";
        return;
      }

      const u = (document.getElementById("userInput").value || "").trim() || "Guest";
      const p = document.getElementById("passInput").value;

      if (p === "admin123" || p === "staff123") {
        currentUser = u;
        currentRole = p === "admin123" ? "admin" : "staff";
        wrongCount = 0;
        msg.textContent = "";
        document.getElementById("loginBox").classList.add("hidden");
        document.getElementById("appBox").classList.remove("hidden");
        const badgeCls = currentRole === "admin" ? "pill-admin" : "pill-staff";
        document.getElementById("statusBadge").innerHTML =
          `<b>${currentUser}</b> <span class="pill ${badgeCls}">${currentRole.toUpperCase()}</span>`;
        renderInv();
      } else {
        wrongCount++;
        msg.textContent = `Wrong password (${wrongCount}/3)`;
        if (wrongCount >= 3) {
          lockedOut = true;
          msg.textContent = "Account locked after 3 failed attempts.";
          sendAlert("Brute-Force Login Attempt", u, "3 failed login attempts blocked.");
        }
      }
    }

    function logout() {
      currentUser = null;
      currentRole = null;
      document.getElementById("passInput").value = "";
      document.getElementById("appBox").classList.add("hidden");
      document.getElementById("loginBox").classList.remove("hidden");
      document.getElementById("statusBadge").textContent = "Logged Out";
    }

    function renderInv() {
      const body = document.getElementById("invBody");
      body.innerHTML = "";
      inventory.forEach((item, idx) => {
        const low = item.qty < 5;
        body.innerHTML += `
          <tr>
            <td>${item.name}</td>
            <td>${item.qty}</td>
            <td style="color:${low ? "var(--red)" : "var(--green)"}; font-weight:700;">
              ${low ? "Low Stock" : "Normal"}
            </td>
            <td><button type="button" class="btn-del" onclick="removeItem(${idx})">Delete</button></td>
          </tr>
        `;
      });
    }

    function addItem() {
      const name = (document.getElementById("nameInput").value || "").trim();
      const qty = parseInt(document.getElementById("qtyInput").value, 10);
      if (!name || Number.isNaN(qty) || qty <= 0) {
        alert("Enter a valid item name and positive quantity.");
        return;
      }
      if (qty > 500) {
        sendAlert("Bulk Quantity Anomaly", currentUser, `Added ${qty} units of ${name}`);
      }
      inventory.push({ name, qty });
      document.getElementById("nameInput").value = "";
      document.getElementById("qtyInput").value = "";
      renderInv();
    }

    function removeItem(idx) {
      const target = inventory[idx];
      if (currentRole !== "admin") {
        sendAlert("Unauthorized Delete", currentUser, `Attempted to delete '${target.name}'`);
        alert("Blocked: Staff cannot delete stock. Security alert logged.");
        return;
      }
      inventory.splice(idx, 1);
      renderInv();
    }
  </script>
</body>
</html>
