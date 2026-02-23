document.addEventListener("DOMContentLoaded", function () {
    const registerForm = document.getElementById("registerForm");
    const searchForm = document.getElementById("searchForm");

    registerForm.addEventListener("submit", () => {
        alert("Registering missing child...");
    });

    searchForm.addEventListener("submit", () => {
        alert("Searching database for possible matches...");
    });
});
