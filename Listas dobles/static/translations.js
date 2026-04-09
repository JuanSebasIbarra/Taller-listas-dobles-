const translations = {
  es: {
    pageTitle: "Sistema de Turnos Bancarios - Listas Doblemente Enlazadas",
    mainTitle: "Simulador de Turnos y Transacciones Bancarias",
    subtitle: "Python Orientado a Objetos + Listas Doblemente Enlazadas + Frontend Web",
    
    createTicket: "Crear Ticket de Turno",
    customerName: "Nombre del cliente",
    sourceAccount: "Cuenta origen",
    transactionType: "Tipo de transacción",
    amount: "Monto",
    targetAccount: "Cuenta destino",
    priorityTurn: "Turno prioritario",
    createButton: "Crear Ticket",
    
    accounts: "Cuentas",
    processNext: "Procesar Siguiente Turno",
    resetSimulation: "Reiniciar Simulación",
    
    deposit: "Depósito",
    withdraw: "Retiro",
    transfer: "Transferencia",
    
    pendingTurns: "Turnos Pendientes",
    processedHistory: "Historial Procesado",
    
    tableHeaders: {
      id: "#",
      customer: "Cliente",
      type: "Tipo",
      amount: "Monto",
      account: "Cuenta",
      priority: "Prioritario",
      status: "Estado",
      message: "Mensaje",
      processedAt: "Procesado En",
    },
    
    noMessages: {
      pending: "Sin turnos pendientes.",
      history: "Sin turnos procesados aún.",
    },
    
    feedback: {
      chooseOne: "Elige uno",
      yes: "Sí",
      no: "No",
    },
  },
  en: {
    pageTitle: "Bank Turn System - Doubly Linked Lists",
    mainTitle: "Bank Turn and Transaction Simulator",
    subtitle: "Object-Oriented Python + Doubly Linked Lists + Web Frontend",
    
    createTicket: "Create Turn Ticket",
    customerName: "Customer name",
    sourceAccount: "Source account",
    transactionType: "Transaction type",
    amount: "Amount",
    targetAccount: "Target account",
    priorityTurn: "Priority turn",
    createButton: "Create Ticket",
    
    accounts: "Accounts",
    processNext: "Process Next Turn",
    resetSimulation: "Reset Simulation",
    
    deposit: "Deposit",
    withdraw: "Withdraw",
    transfer: "Transfer",
    
    pendingTurns: "Pending Turns",
    processedHistory: "Processed History",
    
    tableHeaders: {
      id: "#",
      customer: "Customer",
      type: "Type",
      amount: "Amount",
      account: "Account",
      priority: "Priority",
      status: "Status",
      message: "Message",
      processedAt: "Processed At",
    },
    
    noMessages: {
      pending: "No pending turns.",
      history: "No processed turns yet.",
    },
    
    feedback: {
      chooseOne: "Choose one",
      yes: "Yes",
      no: "No",
    },
  },
};

let currentLanguage = localStorage.getItem("language") || "es";

function t(key) {
  const keys = key.split(".");
  let value = translations[currentLanguage];
  for (const k of keys) {
    value = value[k];
  }
  return value;
}

function setLanguage(lang) {
  if (translations[lang]) {
    currentLanguage = lang;
    localStorage.setItem("language", lang);
    updatePageLanguage();
    document.querySelector(".lang-btn.active").classList.remove("active");
    document.querySelector(`[data-lang="${lang}"]`).classList.add("active");
  }
}

function updatePageLanguage() {
  document.title = t("pageTitle");
  document.querySelector("header h1").textContent = t("mainTitle");
  document.querySelector("header p").textContent = t("subtitle");
  
  // Actualizar labels del formulario
  document.querySelectorAll("[data-i18n]").forEach((el) => {
    el.textContent = t(el.dataset.i18n);
  });
  
  // Actualizar placeholders
  document.querySelector("input[name='customer_name']").placeholder = t("customerName");
  
  // Actualizar opciones de select
  document.querySelectorAll("select option").forEach((option) => {
    const key = option.dataset.i18n;
    if (key) {
      option.textContent = t(key);
    }
  });
  
  // Actualizar encabezados de tablas
  document.querySelectorAll("th[data-i18n]").forEach((th) => {
    th.textContent = t(th.dataset.i18n);
  });
  
  // Actualizar textos de tablas vacías
  updateTableEmptyStates();
}

function updateTableEmptyStates() {
  const pending = document.querySelector("#pending-body tr");
  if (pending && pending.textContent.includes("Sin turnos") || pending.textContent.includes("No pending")) {
    pending.innerHTML = `<td colspan="6">${t("noMessages.pending")}</td>`;
  }
  
  const history = document.querySelector("#history-body tr");
  if (history && history.textContent.includes("Sin turnos") || history.textContent.includes("No processed")) {
    history.innerHTML = `<td colspan="5">${t("noMessages.history")}</td>`;
  }
}

// Inicializar idioma al cargar
document.addEventListener("DOMContentLoaded", () => {
  const langBtn = document.querySelector(`[data-lang="${currentLanguage}"]`);
  if (langBtn) {
    langBtn.classList.add("active");
  }
  updatePageLanguage();
});
