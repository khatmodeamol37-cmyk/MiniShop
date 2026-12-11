
const cartItemsElement = document.getElementById("cartItems");
const totalElement = document.getElementById("total");
const messageElement = document.getElementById("message");

async function loadCart() {
    if (!localStorage.getItem("access_token")) {
        messageElement.textContent = "Please log in to view your cart.";
        cartItemsElement.replaceChildren();
        totalElement.textContent = "";
        return;
    }

    try {
        const cart = await apiRequest("/cart/");

        cartItemsElement.replaceChildren();
        messageElement.textContent = "";

        if (cart.items.length === 0) {
            cartItemsElement.textContent = "Your cart is empty.";
        }

        cart.items.forEach(item => {
            const row = document.createElement("div");
            row.className = "item-row";

            const details = document.createElement("div");

            const name = document.createElement("strong");
            name.textContent = item.product_name;

            const quantity = document.createElement("p");
            quantity.textContent = `Quantity: ${item.quantity}`;

            const subtotal = document.createElement("p");
            subtotal.textContent =
                `Subtotal: ₹${Number(item.subtotal).toLocaleString("en-IN")}`;

            details.append(name, quantity, subtotal);

            const actions = document.createElement("div");
            actions.className = "actions";

            const updateButton = document.createElement("button");
            updateButton.textContent = "Update Quantity";

            updateButton.addEventListener("click", async () => {
                const newQuantity = Number(
                    prompt("Enter new quantity:", String(item.quantity))
                );

                if (!Number.isInteger(newQuantity) || newQuantity < 1) {
                    alert("Enter a positive whole number.");
                    return;
                }

                try {
                    await apiRequest(`/cart/items/${item.id}`, {
                        method: "PUT",
                        body: JSON.stringify({
                            quantity: newQuantity
                        })
                    });

                    await loadCart();

                } catch (error) {
                    alert(error.message);
                }
            });

            const removeButton = document.createElement("button");
            removeButton.className = "danger";
            removeButton.textContent = "Remove";

            removeButton.addEventListener("click", async () => {
                try {
                    await apiRequest(`/cart/items/${item.id}`, {
                        method: "DELETE"
                    });

                    await loadCart();

                } catch (error) {
                    alert(error.message);
                }
            });

            actions.append(updateButton, removeButton);
            row.append(details, actions);
            cartItemsElement.appendChild(row);
        });

        totalElement.textContent =
            `Total: ₹${Number(cart.total).toLocaleString("en-IN")}`;

    } catch (error) {
        messageElement.textContent = error.message;
    }
}

document.getElementById("checkoutButton")
    .addEventListener("click", async () => {
        if (!localStorage.getItem("access_token")) {
            alert("Please log in before placing an order.");
            window.location.href = "login.html";
            return;
        }

        if (!confirm("Are you sure you want to place this order?")) {
            return;
        }

        try {
            const order = await apiRequest("/orders/", {
                method: "POST"
            });

            alert(`Order #${order.id} placed successfully!`);
            window.location.href = "orders.html";

        } catch (error) {
            messageElement.textContent = error.message;
        }
    });

loadCart();
