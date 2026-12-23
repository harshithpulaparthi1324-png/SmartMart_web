let cart = [];
try { cart = JSON.parse(localStorage.getItem("luma-cart") || "[]"); } catch (_) {}
if (!Array.isArray(cart)) cart = [];
const dialog = document.getElementById("cart-dialog");
function refresh() {
  document.getElementById("cart-count").textContent = cart.length;
  try { localStorage.setItem("luma-cart", JSON.stringify(cart)); } catch (_) {}
}
document.querySelectorAll(".add").forEach(button => {
  button.addEventListener("click", () => {
    cart.push({name: button.dataset.name, price: Number(button.dataset.price)});
    refresh();
    button.textContent = "Added";
    setTimeout(() => { button.textContent = "Add to cart"; }, 900);
  });
});
document.getElementById("cart-open").onclick = () => {
  const items = document.getElementById("cart-items");
  items.replaceChildren();
  cart.forEach((p, i) => {
    const line = document.createElement("div");
    line.className = "cart-line";
    const text = document.createElement("span");
    text.textContent = p.name + " — Rs. " + p.price.toLocaleString("en-IN");
    const remove = document.createElement("button");
    remove.textContent = "Remove";
    remove.onclick = () => { cart.splice(i, 1); refresh(); document.getElementById("cart-open").click(); };
    line.append(text, remove);
    items.append(line);
  });
  if (!cart.length) items.textContent = "Your cart is empty.";
  document.getElementById("cart-total").textContent =
    "Total: Rs. " + cart.reduce((sum, p) => sum + p.price, 0).toLocaleString("en-IN");
  if (!dialog.open) dialog.showModal();
};
document.getElementById("cart-close").onclick = () => dialog.close();
refresh();
