<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>SECURE NET — StockGuard AI</title>
  <style>
    :root {
      --bg: #0B1220;
      --surface: #111827;
      --border: #1E293B;
      --accent: #00B4D8;
      --ok: #22C55E;
      --danger: #EF4444;
      --text: #F8FAFC;
      --muted: #94A3B8;
    }

    * {
      box-sizing: border-box;
      margin: 0;
      padding: 0;
      font-family: system-ui, -apple-system, sans-serif;
    }

    body {
      background: var(--bg);
      color: var(--text);
      padding: 20px;
    }

    .container {
      max-width: 1020px;
      margin: 0 auto;
    }

    header {
      display: flex;
      justify-content: space-between;
      align-items: center;
      flex-wrap: wrap;
      gap: 10px;
      padding-bottom: 14px;
      margin-bottom: 20px;
      border-bottom: 1px solid var(--border);
    }

    .brand {
      font-size: 20px;
      font-weight: 700;
      color: var(--accent);
    }

    .card {
      background: var(--surface);
      border: 1px solid var(--border);
      border-radius: 10px;
      padding: 18px;
      margin-bottom: 18px;
    }

    h2 {
      font-size: 17px;
      color: var(--accent);
      margin-bottom: 12px;
    }

    .grid {
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
      gap: 18px;
    }

    input, button {
      width: 100%;
      padding: 10px 12px;
      margin-bottom: 10px;
      border-radius: 6px;
      border: 1px solid #334155;
      background: #0F172A;
      color: var(--text);
      font-size: 14px;
    }

    button {
      background: var(--accent);
      color: #060A12;
      font-weight: 700;
      border: none;
      cursor: pointer;
    }

    button:hover {
      opacity: 0.92;
    }

    .btn-del {
      width: auto;
      margin: 0;
      padding: 6px 12px;
      background: var(--danger);
      color: #fff;
    }

    .btn-wa {
      display: inline-block;
      margin-top: 10px;
      padding: 9px 14px;
      border-radius: 6px;
      background: #25D366;
      color: #060A12;
      font-weight: 700;
      text-decoration: none;
      font-size: 13px;
    }

    .alert-box {
      display: none;
      background: rgba(239, 68, 68, 0.14);
      border: 1px solid var(--danger);
      border-radius: 10px;
      padding: 15px;
      margin-bottom: 18px;
    }

    table {
      width: 100%;
      border-collapse: collapse;
      margin-top: 8px;
    }

    th, td {
      text-align: left;
      padding: 10px;
      border-bottom: 1px solid var(--border);
      font-size: 14px;
    }

    th {
      color: var(--muted);
    }

    .log-entry {
      background: #0F172A;
      border-left: 3px solid var(--danger);
      padding: 9px 12px;
      border-radius: 4px;
      margin-bottom: 8px;
      font-size: 13px;
    }

    .badge {
      padding: 4px 10px;
      border-radius: 999px;
      font-size: 11px;
      font-weight: 700;
    }

    .badge-admin {
      background: rgba(34, 197, 94, 0.18);
      color: var(--ok);
      border: 1px solid var(--ok);
    }

    .badge-staff {
      background: rgba(239, 68, 68, 0.18);
      color: var(--danger);
      border: 1px solid var(--danger);
    }

    .hidden {
      display: none;
    }
  </style>
</head>
<body>
  <div class="container">
    <header>
      <div class="brand">SECURE NET | StockGuard AI</div>
      <div id="sessionInfo" style="font-size: 13px; color: var(--muted);">Logged Out</div>
    </header>

    <div id="alertBanner" class="alert-box">
      <div style="color: var(--danger); font-weight: 700;">SECURITY ALERT</div>
      <div id="alertText" style="margin-top: 6px; font-size: 14px;"></div>
      <div style="margin-top: 6px; font-size: 12px; color: var(--muted);">
        Targets: <b>raiattiq25@gmail.com</b> &amp; <b>03241700913</b>
      </div>
      <a id="waAlertBtn" href="#" target="_blank" rel="noopener noreferrer" class="btn-wa">
        Alert on WhatsApp (03241700913)
      </a>
    </div>

    <div id="loginCard" class="card" style="max-width: 420px; margin: 30px auto;">
      <h2>Login</h2>
      <p style="font-size: 12px; color: var(--muted); margin-bottom: 12px;">
        Admin: <b>admin123</b> | Staff: <b>staff123</b> (3 wrong tries trigger alert)
      </p>
      <input id="username" type="text" placeholder="Username" />
      <input id="password" type="password" placeholder="Password" />
      <button type="button" onclick="loginUser()">Sign In</button>
      <div id="loginFeedback" style="color: var(--danger); font-size: 13px; min-height: 18px;"></div>
    </div>

    <div id="dashboard" class="hidden">
      <div class="grid">
        <div class="card">
          <h2>Add Stock Item</h2>
          <input id="stockName" type="text" placeholder="Item Name" />
          <input id="stockQty" type="number" placeholder="Quantity" />
          <button type="button" onclick="addStockItem()">Add Item</button>
        </div>

        <div class="card">
          <h2>Security Alerts Log</h2>
          <div id="alertsFeed">
            <div style="color: var(--muted); font-size: 13px;">No security alerts yet.</div>
          </div>
        </div>
      </div>

      <div class="card">
        <div style="display: flex; justify-content: space-between; align-items: center; gap: 10px;">
          <h2 style="margin: 0;">Stock Inventory</h2>
          <button type="button" onclick="logoutUser()" style="width: auto; margin: 0; background: #334155; color: #fff;">Logout</button>
        </div>
        <table>
          <thead>
            <tr>
              <th>Item</th>
              <th>Quantity</th>
              <th>Status</th>
              <th>Action</th>
            </tr>
          </thead>
          <tbody id="stockRows"></tbody>
        </table>
      </div>

      <!-- PERSONAL CUSTOM SECTION -->
      <div id="personalSection" class="card">
        <h2>Custom Module</h2>
        <div id="personalOutput" style="font-size: 14px; color: var(--muted);">
          Add your custom UI or logic inside the PERSONAL CODE block below.
        </div>
      </div>
    </div>
  </div>

  <script>
    const TARGET_EMAIL = "raiattiq25@gmail.com";
    const TARGET_WHATSAPP = "923241700913";

    let activeUser = null;
    let activeRole = null;
    let failedLogins = 0;
    let systemLocked = false;

    let items = [
      { name: "Cisco Switch", qty: 14 },
      { name: "Security Token", qty: 3 },
      { name: "Edge Server", qty: 7 }
    ];

    function raiseAlert(type, user, detail) {
      const stamp = new Date().toLocaleString();
      const message = `${type}: ${detail} (User: ${user})`;

      document.getElementById("alertText").textContent = message;
      document.getElementById("alertBanner").style.display = "block";

      const encoded = encodeURIComponent(
        `[SECURE NET ALERT]\nType: ${type}\nUser: ${user}\nDetail: ${detail}\nTime: ${stamp}\nEmail: ${TARGET_EMAIL}`
      );
      document.getElementById("waAlertBtn").href = `https://wa.me/${TARGET_WHATSAPP}?text=${encoded}`;

      const feed = document.getElementById("alertsFeed");
      if (feed.textContent.includes("No security alerts yet")) {
        feed.innerHTML = "";
      }

      const entry = document.createElement("div");
      entry.className = "log-entry";
      entry.innerHTML = `<strong>[${stamp}] ${type}</strong><br>User: ${user} — ${detail}`;
      feed.prepend(entry);

      // Call personal hook if defined
      if (typeof onPersonalAlert === "function") {
        onPersonalAlert({ type, user, detail, stamp, email: TARGET_EMAIL });
      }
    }

    function loginUser() {
      const feedback = document.getElementById("loginFeedback");
      if (systemLocked) {
        feedback.textContent = "Login locked due to repeated failed attempts.";
        return;
      }

      const user = (document.getElementById("username").value || "").trim() || "Guest";
      const pass = document.getElementById("password").value;

      if (pass === "admin123" || pass === "staff123") {
        activeUser = user;
        activeRole = pass === "admin123" ? "admin" : "staff";
        failedLogins = 0;
        feedback.textContent = "";

        document.getElementById("loginCard").classList.add("hidden");
        document.getElementById("dashboard").classList.remove("hidden");

        const roleClass = activeRole === "admin" ? "badge-admin" : "badge-staff";
        document.getElementById("sessionInfo").innerHTML =
          `<b>${activeUser}</b> <span class="badge ${roleClass}">${activeRole.toUpperCase()}</span>`;

        renderStockRows();
      } else {
        failedLogins++;
        feedback.textContent = `Invalid password (${failedLogins}/3)`;
        if (failedLogins >= 3) {
          systemLocked = true;
          feedback.textContent = "System locked! Security alert raised.";
          raiseAlert("Brute-Force Attempt", user, "3 failed login attempts blocked.");
        }
      }
    }

    function logoutUser() {
      activeUser = null;
      activeRole = null;
      document.getElementById("password").value = "";
      document.getElementById("dashboard").classList.add("hidden");
      document.getElementById("loginCard").classList.remove("hidden");
      document.getElementById("sessionInfo").textContent = "Logged Out";
    }

    function renderStockRows() {
      const tbody = document.getElementById("stockRows");
      tbody.innerHTML = "";

      items.forEach((item, index) => {
        const isLow = item.qty < 5;
        tbody.innerHTML += `
          <tr>
            <td>${item.name}</td>
            <td>${item.qty}</td>
            <td style="color: ${isLow ? "var(--danger)" : "var(--ok)"}; font-weight: 700;">
              ${isLow ? "Low Stock" : "Available"}
            </td>
            <td>
              <button type="button" class="btn-del" onclick="deleteStockItem(${index})">Delete</button>
            </td>
          </tr>
        `;
      });
    }

    function addStockItem() {
      const name = (document.getElementById("stockName").value || "").trim();
      const qty = parseInt(document.getElementById("stockQty").value, 10);

      if (!name || Number.isNaN(qty) || qty <= 0) {
        alert("Please enter a valid item name and quantity greater than 0.");
        return;
      }

      if (qty > 500) {
        raiseAlert("Bulk Quantity Spike", activeUser, `Added ${qty} units of '${name}'`);
      }

      items.push({ name, qty });
      document.getElementById("stockName").value = "";
      document.getElementById("stockQty").value = "";
      renderStockRows();
    }

    function deleteStockItem(index) {
      const target = items[index];
      if (activeRole !== "admin") {
        raiseAlert("Unauthorized Delete", activeUser, `Tried to delete '${target.name}'`);
        alert("Permission denied: Only Admin can delete items.");
        return;
      }

      items.splice(index, 1);
      renderStockRows();
    }

    // === PERSONAL CODE START ===
    function onPersonalAlert(alertData) {
      const box = document.getElementById("personalOutput");
      if (box) {
        box.textContent = `Last Alert Captured: ${alertData.type} (${alertData.stamp})`;
      }
    }
    // === PERSONAL CODE END ===
  </script>
</body>
</html>
