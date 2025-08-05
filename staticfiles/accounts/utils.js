// utils.js
async function refreshAccessTokenIfNeeded() {
    const refreshToken = localStorage.getItem("refresh_token");

    if (!refreshToken) {
        alert("Session expired. Please login again.");
        window.location.href = "/login/";
        return;
    }

    const response = await fetch("/accounts/api/token/refresh/", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ refresh: refreshToken })
    });

    if (response.ok) {
        const data = await response.json();
        localStorage.setItem("access_token", data.access);
    } else {
        alert("Session expired. Please login again.");
        localStorage.removeItem("access_token");
        localStorage.removeItem("refresh_token");
        window.location.href = "/login/";
    }
}
