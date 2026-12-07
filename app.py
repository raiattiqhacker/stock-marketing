<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>SECURE NET - StockGuard AI Security System</title>
  <!-- EmailJS SDK -->
  <script src="https://cdn.jsdelivr.net/npm/@emailjs/browser@4/dist/email.min.js"></script>
  <style>
    :root {
      --bg-dark: #0B1220;
      --card-bg: #111827;
      --cyber-blue: #00B4D8;
      --green: #22C55E;
      --red: #EF4444;
      --text-white: #F8FAFC;
      --text-muted: #94A3B8;
    }
    * { box-sizing: border-box; margin: 0; padding: 0; font-family: 'Segoe UI', sans-serif; }
    body { background: var(--bg-dark); color: var(--text-white); padding: 20px; }
    .header { display: flex; justify-content: space-between; align-items: center; border-bottom: 1px solid #1E293B; padding-bottom: 15px; margin-bottom: 20px; }
    .brand { font-size: 22px; font-weight: bold; color: var(--cyber-blue); letter-spacing: 1px; }
    .badge { padding: 5px 12px; border-radius: 20px; font-size: 12px; font-weight: bold; }
    .badge-admin { background: rgba(34, 197, 94, 0.2); color: var(--green); border: 1px solid var(--green); }
    .badge-staff { background: rgba(239, 68, 68, 0.2); color: var(--red); border: 1px solid var(--red); }

    .container { max-width: 1000px; margin: auto; }
    .card { background: var(--card-bg); border: 1px solid #1E293B; border-radius: 10px; padding: 20px; margin-bottom: 20px; }
    h2 { font-size: 18px; margin-bottom: 15px; color: var(--cyber-blue); }

    .grid { display: grid; grid-template-columns: 1fr 1fr; gap: 20px; }
    @media (max-width: 768px) { .grid { grid-template-columns: 1fr; } }

    input, select, button {
      width: 100%; padding: 10px; margin-bottom: 10px; border-radius: 6px;
      border: 1px solid #334155; background: #0F172A; color: var(--text-white);
    }
    button { background: var(--cyber-blue); color: #000; font-weight: bold; cursor: pointer; border: none; }
    button:hover { opacity: 0.9; }
    .btn-danger { background: var(--red); color: white; width: auto; padding: 6px 12px; }
    .btn-whatsapp { background: #25D366; color: #000; display: inline-block; text-decoration: none; padding: 10px 15px; border-radius: 6px; font-weight: bold; margin-top: 10px; }

    table { width: 100%; border-collapse: collapse; margin-top: 10px; }
    th, td { text-align: left; padding: 10px; border-bottom: 1px solid #1E293B; font-size: 14px; }
    th { color: var(--text-muted); }

    .alert-box {
      display: none; background: rgba(239, 68, 68, 0.15); border: 1px solid var(--red);
      padding: 15px; border-radius: 8px; margin-bottom: 20px;
    }
    .log-item { font-size: 13px; padding: 8px; border-left: 3px solid var(--red); background: #0F172A; margin-bottom: 8px; }
    .hidden { display: none; }
  </style>
</head>
<body>

<div class="container">
  <div class="header">
    <div class="brand">🛡️ SECURE NET | StockGuard AI</div>
    <div id="userStatus">Not Logged In</div>
  </div>

  <!-- SECURITY ALERT BANNER -->
  <div id="securityAlertBanner" class="alert-box">
    <strong style="color: #EF4444;">🚨 SECURITY VIOLATION DETECTED!</strong>
    <p id="alertMessageText" style="margin-top: 5px; font-size: 14px;"></p>
    <p style="font-size: 12px; color: #94A3B8; margin-top: 4px;">
      Email alert dispatched to: <b>raiattiq25@gmail.com</b>
    </p>
    <a id="whatsappAlertBtn" href="#" target="_blank" class="btn-whatsapp">
      📲 Send Instant WhatsApp Alert to 03241700913
    </a>
  </div>

  <!-- LOGIN SECTION -->
  <div id="loginSection" class="card" style="max-width: 420px; margin: 40px auto;">
    <h2>🔐 System Authentication</h2>
    <p style="font-size: 12px; color: var(--text-muted); margin-bottom: 12px;">
      Admin Pass: <code>admin123</code> | Staff Pass: <code>staff123</code><br>
      (3 galat passwords par Email + WhatsApp alert trigger hoga)
    </p>
    <input type="text" id="usernameInput" placeholder="Enter Username (e.g. Attiq)" />
    <input type="password" id="passwordInput" placeholder="Enter Password" />
    <button onclick="handleLogin()">Login</button>
    <p id="loginError" style="color: var(--red); font-size: 13px; margin-top: 5px;"></p>
  </div>

  <!-- DASHBOARD SECTION -->
  <div id="dashboardSection" class="hidden">
    <div class="grid">
      <!-- ADD STOCK CARD -->
      <div class="card">
        <h2>📦 Add Stock Item</h2>
        <input type="text" id="itemName" placeholder="Item Name (e.g. Cisco Router)" />
        <input type="number" id="itemQty" placeholder="Quantity" />
        <button onclick="addStock()">Add to Inventory</button>
      </div>

      <!-- LIVE SECURITY LOGS CARD -->
      <div class="card">
        <h2>🛡️ Live SOC Security Logs</h2>
        <div id="securityLogsContainer">
          <p style="color: var(--text-muted); font-size: 13px;">No security threats detected yet.</p>
        </div>
      </div>
    </div>

    <!-- INVENTORY TABLE -->
    <div class="card">
      <div style="display: flex; justify-content: space-between; align-items: center;">
        <h2>📊 Stock Inventory</h2>
        <button onclick="logout()" style="width: auto; background: #334155; color: white;">Logout</button>
      </div>
      <table>
        <thead>
          <tr>
            <th>Item Name</th>
            <th>Quantity</th>
            <th>Status</th>
            <th>Action</th>
          </tr>
        </thead>
        <tbody id="stockTableBody"></tbody>
      </table>
    </div>
  </div>
</div>

<script>
  // ================= CONFIGURATION =================
  const ADMIN_EMAIL = "raiattiq25@gmail.com";
  const ADMIN_PHONE_WA = "923241700913"; // 03241700913 in international format

  // EmailJS Keys (Replace these 3 values from your emailjs.com dashboard)
  const EMAILJS_PUBLIC_KEY = "YOUR_PUBLIC_KEY";
  const EMAILJS_SERVICE_ID = "YOUR_SERVICE_ID";
  const EMAILJS_TEMPLATE_ID = "YOUR_TEMPLATE_ID";

  // Initialize EmailJS
  if (EMAILJS_PUBLIC_KEY !== "YOUR_PUBLIC_KEY") {
    emailjs.init(EMAILJS_PUBLIC_KEY);
  }

  // ================= STATE =================
  let currentUser = null;
  let currentRole = null;
  let failedAttempts = 0;
  let isLocked = false;

  let stockItems = [
    { id: 1, name: "Dell Latitude Laptop", qty: 15 },
    { id: 2, name: "TP-Link Security Switch", qty: 8 },
    { id: 3, name: "Biometric Scanner", qty: 4 }
  ];

  // ================= ALERT ENGINE =================
  function triggerSecurityAlert(alertType, userName, details) {
    const timestamp = new Date().toLocaleString();
    const fullMessage = `[SECURE NET ALERT]\nType: ${alertType}\nUser: ${userName}\nDetails: ${details}\nTime: ${timestamp}\nTarget Email: ${ADMIN_EMAIL}`;

    // 1. Show Red Alert Banner on Screen
    const banner = document.getElementById("securityAlertBanner");
    document.getElementById("alertMessageText").innerText = `${alertType} — ${details} (User: ${userName})`;
    banner.style.display = "block";

    // 2. Prepare WhatsApp Link for 03241700913
    const waUrl = `https://wa.me/${ADMIN_PHONE_WA}?text=${encodeURIComponent(fullMessage)}`;
    const waBtn = document.getElementById("whatsappAlertBtn");
    waBtn.href = waUrl;

    // 3. Log in Dashboard SOC Panel
    const logsContainer = document.getElementById("securityLogsContainer");
    if (logsContainer.innerHTML.includes("No security threats")) {
      logsContainer.innerHTML = "";
    }
    const logDiv = document.createElement("div");
    logDiv.className = "log-item";
    logDiv.innerHTML = `<strong>[${timestamp}] ${alertType}</strong><br>User: ${userName} | ${details}`;
    logsContainer.prepend(logDiv);

    // 4. Send Email via EmailJS to raiattiq25@gmail.com
    if (EMAILJS_PUBLIC_KEY !== "YOUR_PUBLIC_KEY") {
      emailjs.send(EMAILJS_SERVICE_ID, EMAILJS_TEMPLATE_ID, {
        to_email: ADMIN_EMAIL,
        alert_type: alertType,
        user_name: userName,
        details: details,
        time: timestamp
      }).then(() => {
        console.log("Email alert sent to " + ADMIN_EMAIL);
      }).catch(err => {
        console.error("EmailJS Error:", err);
      });
    } else {
      console.warn("EmailJS keys not set yet. Alert simulated for:", ADMIN_EMAIL);
    }
  }

  // ================= AUTHENTICATION =================
  function handleLogin() {
    if (isLocked) {
      document.getElementById("loginError").innerText = "Account Locked due to Brute-Force attempts!";
      return;
    }

    const user = document.getElementById("usernameInput").value.trim() || "Unknown User";
    const pass = document.getElementById("passwordInput").value;

    if (pass === "admin123") {
      currentUser = user;
      currentRole = "admin";
      failedAttempts = 0;
      showDashboard();
    } else if (pass === "staff123") {
      currentUser = user;
      currentRole = "staff";
      failedAttempts = 0;
      showDashboard();
    } else {
      failedAttempts++;
      document.getElementById("loginError").innerText = `Invalid password! Attempt ${failedAttempts}/3`;

      if (failedAttempts >= 3) {
        isLocked = true;
        document.getElementById("loginError").innerText = "SYSTEM LOCKED! Security alert sent to Admin.";
        triggerSecurityAlert(
          "Brute-Force Login Attack",
          user,
          "3 consecutive failed login attempts detected."
        );
      }
    }
  }

  function showDashboard() {
    document.getElementById("loginSection").classList.add("hidden");
    document.getElementById("dashboardSection").classList.remove("hidden");
    const badgeClass = currentRole === "admin" ? "badge-admin" : "badge-staff";
    document.getElementById("userStatus").innerHTML =
      `Logged in as <b>${currentUser}</b> <span class="badge ${badgeClass}">${currentRole.toUpperCase()}</span>`;
    renderStock();
  }

  function logout() {
    currentUser = null;
    currentRole = null;
    document.getElementById("dashboardSection").classList.add("hidden");
    document.getElementById("loginSection").classList.remove("hidden");
    document.getElementById("passwordInput").value = "";
    document.getElementById("userStatus").innerText = "Not Logged In";
  }

  // ================= STOCK OPERATIONS =================
  function renderStock() {
    const tbody = document.getElementById("stockTableBody");
    tbody.innerHTML = "";
    stockItems.forEach((item, index) => {
      const status = item.qty < 5
        ? `<span style="color:#EF4444; font-weight:bold;">Low Stock</span>`
        : `<span style="color:#22C55E;">In Stock</span>`;

      tbody.innerHTML += `
        <tr>
          <td>${item.name}</td>
          <td>${item.qty}</td>
          <td>${status}</td>
          <td><button class="btn-danger" onclick="deleteStock(${index})">Delete</button></td>
        </tr>
      `;
    });
  }

  function addStock() {
    const name = document.getElementById("itemName").value.trim();
    const qty = parseInt(document.getElementById("itemQty").value);

    if (!name || isNaN(qty) || qty <= 0) {
      alert("Please enter valid item name and quantity.");
      return;
    }

    // Anomaly Detection: Sudden huge entry (> 500 units)
    if (qty > 500) {
      triggerSecurityAlert(
        "Unusual Bulk Stock Entry",
        currentUser,
        `Added unusually large quantity (${qty} units) of ${name}`
      );
    }

    stockItems.push({ id: Date.now(), name, qty });
    document.getElementById("itemName").value = "";
    document.getElementById("itemQty").value = "";
    renderStock();
  }

  function deleteStock(index) {
    const item = stockItems[index];

    // Role-Based Access Control (RBAC) Check
    if (currentRole !== "admin") {
      triggerSecurityAlert(
        "Unauthorized Delete Attempt",
        currentUser,
        `Staff user tried to delete '${item.name}' (Qty: ${item.qty})`
      );
      alert("ACCESS DENIED! Only Admin can delete stock. Incident reported to raiattiq25@gmail.com.");
      return;
    }

    stockItems.splice(index, 1);
    renderStock();
  }
</script>

</body>
</html>
