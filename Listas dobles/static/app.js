const feedback = document.getElementById("feedback");
const pendingBody = document.getElementById("pending-body");
const historyBody = document.getElementById("history-body");
const accountsBox = document.getElementById("accounts");
const form = document.getElementById("ticket-form");
const transactionType = document.getElementById("transaction_type");
const targetWrapper = document.getElementById("target-wrapper");
const processBtn = document.getElementById("process-btn");
const resetBtn = document.getElementById("reset-btn");

const money = new Intl.NumberFormat("en-US", {
  style: "currency",
  currency: "USD",
});

function setFeedback(message, isError = false) {
  feedback.textContent = message;
  feedback.classList.toggle("error", isError);
}

function badge(status) {
  return `<span class="badge ${status}">${status}</span>`;
}

function renderAccounts(accounts) {
  accountsBox.innerHTML = Object.entries(accounts)
    .map(([id, balance]) => {
      return `
        <div class="card">
          <div class="label">${id}</div>
          <div class="value">${money.format(balance)}</div>
        </div>
      `;
    })
    .join("");
}

function renderPending(tickets) {
  if (!tickets.length) {
    pendingBody.innerHTML = `<tr><td colspan="6">${t("noMessages.pending")}</td></tr>`;
    return;
  }

  pendingBody.innerHTML = tickets
    .map((t) => {
      return `
        <tr>
          <td>${t.ticket_id}</td>
          <td>${t.customer_name}</td>
          <td>${t.transaction_type}</td>
          <td>${money.format(t.amount)}</td>
          <td>${t.account_id}${t.target_account_id ? ` → ${t.target_account_id}` : ""}</td>
          <td>${t.priority ? t("feedback.yes") : t("feedback.no")}</td>
        </tr>
      `;
    })
    .join("");
}

function renderHistory(items) {
  if (!items.length) {
    historyBody.innerHTML = `<tr><td colspan="5">${t("noMessages.history")}</td></tr>`;
    return;
  }

  historyBody.innerHTML = items
    .map((h) => {
      return `
        <tr>
          <td>${h.ticket_id}</td>
          <td>${h.customer_name}</td>
          <td>${badge(h.status)}</td>
          <td>${h.message}</td>
          <td>${h.processed_at || "-"}</td>
        </tr>
      `;
    })
    .join("");
}

async function refreshState() {
  const response = await fetch("/api/state");
  const data = await response.json();
  renderAccounts(data.accounts);
  renderPending(data.pending_turns);
  renderHistory(data.history);
}

transactionType.addEventListener("change", () => {
  const isTransfer = transactionType.value === "transfer";
  targetWrapper.classList.toggle("hidden", !isTransfer);
  document.getElementById("target_account_id").required = isTransfer;
});

form.addEventListener("submit", async (event) => {
  event.preventDefault();
  const formData = new FormData(form);

  const payload = {
    customer_name: formData.get("customer_name"),
    account_id: formData.get("account_id"),
    transaction_type: formData.get("transaction_type"),
    amount: Number(formData.get("amount")),
    target_account_id: formData.get("target_account_id") || null,
    priority: formData.get("priority") === "on",
  };

  const response = await fetch("/api/tickets", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(payload),
  });

  const data = await response.json();

  if (!data.ok) {
    setFeedback(data.error || "Could not create ticket.", true);
    return;
  }

  setFeedback(`Ticket #${data.ticket.ticket_id} created.`);
  form.reset();
  targetWrapper.classList.add("hidden");
  await refreshState();
});

processBtn.addEventListener("click", async () => {
  const response = await fetch("/api/process-next", { method: "POST" });
  const data = await response.json();

  if (!data.ok) {
    setFeedback(data.error || "No turn processed.", true);
    return;
  }

  const t = data.ticket;
  const result = t.status === "processed" ? "processed" : "rejected";
  setFeedback(`Ticket #${t.ticket_id} ${result}: ${t.message}`, t.status !== "processed");
  await refreshState();
});

resetBtn.addEventListener("click", async () => {
  const response = await fetch("/api/reset", { method: "POST" });
  const data = await response.json();

  if (data.ok) {
    setFeedback("Simulation reset completed.");
    await refreshState();
  }
});

refreshState();
