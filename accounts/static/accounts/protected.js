async function fetchProtectedData() {
    await refreshAccessTokenIfNeeded();

    const token = localStorage.getItem("access_token");

    const response = await fetch("/accounts/protected-endpoint/", {
        headers: {
            "Authorization": "Bearer " + token
        }
    });

    const data = await response.json();
    console.log(data);
}
