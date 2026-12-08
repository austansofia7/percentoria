import { compute, formatNumber } from "./calculator.js";

const nav = document.querySelector(".site-nav");
const toggle = document.querySelector(".nav-toggle");
const menu = document.getElementById("site-menu");
const desktop = window.matchMedia("(min-width: 992px)");

function closeMenu() {
  if (!toggle || !menu) return;
  toggle.setAttribute("aria-expanded", "false");
  menu.classList.remove("is-open");
  if (desktop.matches) menu.removeAttribute("inert");
  else menu.setAttribute("inert", "");
}

function openMenu() {
  if (!toggle || !menu) return;
  toggle.setAttribute("aria-expanded", "true");
  menu.classList.add("is-open");
  menu.removeAttribute("inert");
}

function syncMenu() {
  if (!menu || !toggle) return;
  if (desktop.matches) {
    menu.classList.remove("is-open");
    menu.removeAttribute("inert");
    toggle.setAttribute("aria-expanded", "false");
  } else if (toggle.getAttribute("aria-expanded") !== "true") {
    menu.classList.remove("is-open");
    menu.setAttribute("inert", "");
  }
}

if (toggle && menu) {
  syncMenu();
  toggle.addEventListener("click", () => {
    if (toggle.getAttribute("aria-expanded") === "true") closeMenu();
    else openMenu();
  });
  desktop.addEventListener("change", syncMenu);
  document.addEventListener("keydown", (event) => {
    if (event.key === "Escape" && toggle.getAttribute("aria-expanded") === "true") {
      closeMenu();
      toggle.focus();
    }
  });
  menu.querySelectorAll("a").forEach((link) => {
    link.addEventListener("click", () => {
      if (!desktop.matches) closeMenu();
    });
  });
}

function onScroll() {
  if (!nav) return;
  nav.classList.toggle("is-shrunk", window.scrollY > 8);
}

onScroll();
window.addEventListener("scroll", onScroll, { passive: true });

const CHANGE_COPY = {
  change: {
    a: "Eredeti érték",
    b: "Új érték",
    formula: "(új − eredeti) ÷ |eredeti| × 100"
  },
  increase: {
    a: "Kiinduló szám",
    b: "Hány százalékkal nőjön",
    formula: "kiinduló × (1 + százalék ÷ 100)"
  },
  decrease: {
    a: "Kiinduló szám",
    b: "Hány százalékkal csökkenjen",
    formula: "kiinduló × (1 − százalék ÷ 100)"
  }
};

function fieldValue(form, name) {
  const field = form.elements.namedItem(name);
  return field && "value" in field ? field.value : "";
}

function render(form, announce) {
  const kind = form.dataset.kind === "change" ? changeKind(form) : form.dataset.kind;
  const status = form.querySelector(".calc-status");
  const valueEl = form.querySelector(".calc-value");
  const live = form.querySelector("[data-live]");
  const result = compute(kind, fieldValue(form, "a"), fieldValue(form, "b"));

  if (!result.ok) {
    if (result.error === "Enter both numbers." && !announce) {
      valueEl.textContent = "";
      status.textContent = "";
      status.classList.remove("is-error");
      return;
    }
    valueEl.textContent = "";
    status.textContent = result.error;
    status.classList.add("is-error");
    if (announce && live) live.textContent = result.error;
    return;
  }

  const shown = formatNumber(result.value) + result.unit;
  valueEl.textContent = shown;
  status.textContent = result.detail;
  status.classList.remove("is-error");
  if (announce && live) live.textContent = shown + ". " + result.detail;
}

function changeKind(form) {
  const selected = form.querySelector('input[name="change-kind"]:checked');
  return selected ? selected.value : "change";
}

function bindChangeCopy(form) {
  const copy = CHANGE_COPY[changeKind(form)];
  const labelA = form.querySelector("[data-label='a']");
  const labelB = form.querySelector("[data-label='b']");
  const formula = form.querySelector(".calc-formula");
  if (labelA) labelA.textContent = copy.a;
  if (labelB) labelB.textContent = copy.b;
  if (formula) formula.textContent = copy.formula;
}

document.querySelectorAll(".calc").forEach((form) => {
  if (form.dataset.kind === "change") {
    bindChangeCopy(form);
    form.querySelectorAll('input[name="change-kind"]').forEach((radio) => {
      radio.addEventListener("change", () => {
        bindChangeCopy(form);
        render(form, false);
      });
    });
  }
  form.addEventListener("submit", (event) => {
    event.preventDefault();
    render(form, true);
  });
  form.addEventListener("input", (event) => {
    if (event.target && event.target.name === "change-kind") return;
    render(form, false);
  });
  render(form, false);
});

document.querySelectorAll(".faq-toggle").forEach((button) => {
  button.addEventListener("click", () => {
    const panel = document.getElementById(button.getAttribute("aria-controls"));
    const open = button.getAttribute("aria-expanded") === "true";
    button.setAttribute("aria-expanded", open ? "false" : "true");
    if (panel) panel.hidden = open;
  });
});
