const cart = {};
let paymentMethod = "UPI";
const cartItems = document.getElementById("cart-items");
const totalEl = document.getElementById("total");
const countEl = document.getElementById("item-count");
const toast = document.getElementById("toast");

function showToast(message) {
  toast.textContent = message;
  toast.classList.add("show");
  clearTimeout(showToast.timer);
  showToast.timer = setTimeout(() => toast.classList.remove("show"), 1600);
}

document.querySelectorAll(".add-btn").forEach(button => {
  button.addEventListener("click", () => {
    const id = button.dataset.id;
    if (!cart[id]) {
      cart[id] = {
        id,
        name: button.dataset.name,
        price: Number(button.dataset.price),
        emoji: button.dataset.emoji,
        quantity: 0
      };
    }
    cart[id].quantity += 1;
    renderCart();
    showToast(`${cart[id].name} added to cart`);
  });
});

function changeQty(id, amount) {
  if (!cart[id]) return;
  cart[id].quantity += amount;
  if (cart[id].quantity <= 0) delete cart[id];
  renderCart();
}

function renderCart() {
  const entries = Object.values(cart);
  const total = entries.reduce((sum, item) => sum + item.price * item.quantity, 0);
  const count = entries.reduce((sum, item) => sum + item.quantity, 0);
  totalEl.textContent = `₹${total}`;
  countEl.textContent = `${count} item${count === 1 ? "" : "s"}`;

  if (!entries.length) {
    cartItems.innerHTML = `<div class="empty-cart"><span>🛍️</span><strong>Your cart is empty</strong><p>Add products to get started</p></div>`;
    return;
  }

  cartItems.innerHTML = entries.map(item => `
    <div class="cart-row">
      <div><div class="cart-name">${item.emoji} ${escapeHtml(item.name)}</div>
      <div class="cart-sub">₹${item.price} each · ₹${item.price * item.quantity}</div></div>
      <div class="cart-controls">
        <button class="qty-btn" data-action="minus" data-id="${item.id}" aria-label="Decrease quantity">−</button>
        <span class="qty">${item.quantity}</span>
        <button class="qty-btn" data-action="plus" data-id="${item.id}" aria-label="Increase quantity">+</button>
        <button class="remove-btn" data-action="remove" data-id="${item.id}" aria-label="Remove item">×</button>
      </div>
    </div>`).join("");

  cartItems.querySelectorAll("button").forEach(button => {
    button.addEventListener("click", () => {
      const { action, id } = button.dataset;
      if (action === "minus") changeQty(id, -1);
      if (action === "plus") changeQty(id, 1);
      if (action === "remove") { delete cart[id]; renderCart(); }
    });
  });
}

function escapeHtml(value) {
  return value.replace(/[&<>"']/g, char => ({
    "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;"
  })[char]);
}

document.getElementById("clear-cart").addEventListener("click", () => {
  Object.keys(cart).forEach(id => delete cart[id]);
  renderCart();
});

document.querySelectorAll(".payment").forEach(button => {
  button.addEventListener("click", () => {
    paymentMethod = button.dataset.method;
    document.querySelectorAll(".payment").forEach(item => item.classList.remove("active"));
    button.classList.add("active");
  });
});

document.getElementById("checkout").addEventListener("click", () => {
  const entries = Object.values(cart);
  if (!entries.length) {
    showToast("Please add a product first");
    return;
  }
  const total = entries.reduce((sum, item) => sum + item.price * item.quantity, 0);
  const summary = entries.map(item => `${item.name} × ${item.quantity}`).join("\n");
  const confirmed = window.confirm(
    `DEMO ORDER\n\n${summary}\n\nTotal: ₹${total}\nPayment method: ${paymentMethod}\n\nNo real payment will be collected. Confirm test order?`
  );
  if (confirmed) {
    window.alert("Demo order confirmed. No payment was processed and no product was dispensed.");
    Object.keys(cart).forEach(id => delete cart[id]);
    renderCart();
  }
});

function updateClock() {
  const now = new Date();
  document.getElementById("clock").textContent = now.toLocaleString("en-IN", {
    weekday: "short", day: "2-digit", month: "short",
    hour: "2-digit", minute: "2-digit"
  });
}
updateClock();
setInterval(updateClock, 30000);
