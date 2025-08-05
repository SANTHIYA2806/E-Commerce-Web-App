setInterval(() => {
    const refreshToken = localStorage.getItem("refresh_token");
    if (refreshToken) {
        fetch("/accounts/api/token/refresh/", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ refresh: refreshToken })
        })
        .then(res => res.json())
        .then(data => {
            if (data.access) {
                localStorage.setItem("access_token", data.access);
            }
        });
    }
}, 4 * 60 * 1000); // Refresh every 4 minutes
