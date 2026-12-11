
const registerForm = document.getElementById("registerForm");
const loginForm = document.getElementById("loginForm");
const messageElement = document.getElementById("message");

// Registration
if (registerForm) {
    registerForm.addEventListener("submit", async event => {
        event.preventDefault();

        messageElement.textContent = "Creating account...";

        try {
            await apiRequest("/auth/register", {
                method: "POST",
                body: JSON.stringify({
                    name: document.getElementById("name").value.trim(),
                    email: document.getElementById("email").value.trim(),
                    password: document.getElementById("password").value
                })
            });

            messageElement.textContent =
                "Registration successful! Please log in.";

            registerForm.reset();

        } catch (error) {
            messageElement.textContent = error.message;
        }
    });
}

// Login
if (loginForm) {
    loginForm.addEventListener("submit", async event => {
        event.preventDefault();

        messageElement.textContent = "Logging in...";

        try {
            const result = await apiRequest("/auth/login", {
                method: "POST",
                body: JSON.stringify({
                    email: document.getElementById("email").value.trim(),
                    password: document.getElementById("password").value
                })
            });

            localStorage.setItem("access_token", result.access_token);

            messageElement.textContent = "Login successful!";

            window.location.href = "index.html";

        } catch (error) {
            messageElement.textContent = error.message;
        }
    });
}
