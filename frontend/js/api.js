const API_BASE_URL = "http://127.0.0.1:8000";

async function apiRequest(path, options = {}) {
    const headers = {
        ...(options.body
            ? { "Content-Type": "application/json" }
            : {}),
        ...options.headers
    };

    const token = localStorage.getItem("access_token");

    if (token) {
        headers["Authorization"] = `Bearer ${token}`;
    }

    const response = await fetch(
        `${API_BASE_URL}${path}`,
        {
            ...options,
            headers
        }
    );

    const text = await response.text();
    let data = null;

    if (text) {
        try {
            data = JSON.parse(text);
        } catch {
            data = text;
        }
    }

    if (!response.ok) {
        const errorMessage =
            typeof data === "object" && data !== null
                ? data.detail || "Request failed"
                : data || "Request failed";

        throw new Error(errorMessage);
    }

    return data;
}