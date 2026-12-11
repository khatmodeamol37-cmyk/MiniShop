
async function loadOrders() {
    const container = document.getElementById("orders");
    const message = document.getElementById("message");

    if (!localStorage.getItem("access_token")) {
        message.textContent = "Please log in to view your orders.";
        return;
    }

    try {
        const orders = await apiRequest("/orders/");

        container.replaceChildren();

        message.textContent = orders.length
            ? `${orders.length} order(s) found`
            : "You have not placed any orders yet.";

        orders.forEach(order => {
            const card = document.createElement("article");
            card.className = "product-card";

            const heading = document.createElement("h3");
            heading.textContent = `Order #${order.id}`;

            const status = document.createElement("p");
            status.className = "status";
            status.textContent = `Status: ${order.status}`;

            const total = document.createElement("p");
            total.className = "price";
            total.textContent =
                `₹${Number(order.total_amount).toLocaleString("en-IN")}`;

            const list = document.createElement("ul");

            order.items.forEach(item => {
                const li = document.createElement("li");

                li.textContent =
                    `${item.product_name} × ${item.quantity} — ₹${
                        Number(item.subtotal).toLocaleString("en-IN")
                    }`;

                list.appendChild(li);
            });

            card.append(heading, status, total, list);
            container.appendChild(card);
        });

    } catch (error) {
        message.textContent = error.message;
    }
}

loadOrders();
