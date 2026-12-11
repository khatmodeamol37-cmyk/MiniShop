async function loadProducts() {
    const container = document.getElementById("products");
    const message = document.getElementById("message");

    container.replaceChildren();
    message.textContent = "Loading products...";

    try {
        const products = await apiRequest("/products/");

        if (products.length === 0) {
            message.textContent = "No products available.";
            return;
        }

        message.textContent = `${products.length} products available`;

        products.forEach(product => {
            const card = document.createElement("article");
            card.className = "product-card";

            const name = document.createElement("h3");
            name.textContent = product.name;

            const description = document.createElement("p");
            description.textContent = product.description || "";

            const price = document.createElement("p");
            price.className = "price";
            price.textContent =
                `₹${Number(product.price).toLocaleString("en-IN")}`;

            const stock = document.createElement("p");
            stock.textContent = `Available stock: ${product.stock}`;

            const button = document.createElement("button");
            button.textContent = "Add to Cart";
            button.disabled = product.stock < 1;

            button.addEventListener("click", () => {
                addToCart(product.id);
            });

            card.append(name, description, price, stock, button);
            container.appendChild(card);
        });

    } catch (error) {
        message.textContent = error.message;
    }
}

async function addToCart(productId) {
    if (!localStorage.getItem("access_token")) {
        alert("Please log in before adding products to your cart.");
        window.location.href = "login.html";
        return;
    }

    const quantity = Number(
        prompt("Enter quantity:", "1")
    );

    if (!Number.isInteger(quantity) || quantity < 1) {
        alert("Enter a valid positive quantity.");
        return;
    }

    try {
        await apiRequest("/cart/items", {
            method: "POST",
            body: JSON.stringify({
                product_id: productId,
                quantity: quantity
            })
        });

        alert("Product added to cart!");

    } catch (error) {
        alert(error.message);
    }
}

loadProducts();