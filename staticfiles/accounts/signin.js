document.getElementById('signinForm').addEventListener('submit', async function(e) {
    e.preventDefault();

    const email = document.getElementById('email').value.trim();
    const password = document.getElementById('password').value.trim();

    if (!email || !password) {
        alert("Please enter both email and password.");
        return;
    }

    try {
        const response = await fetch('/accounts/api/token/', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ email, password })
        });

        const data = await response.json();

        if (response.ok) {
            alert("Login successful");
            localStorage.setItem('access_token', data.access);
            localStorage.setItem('refresh_token', data.refresh);
            window.location.href = "/mainpage/";  // Ensure slash at end
        } else {
            alert("Login failed: " + (data.detail || "Unknown error"));
        }

    } catch (error) {
        console.error("Login error:", error);
        alert("An error occurred. Please try again.");
    }
});
