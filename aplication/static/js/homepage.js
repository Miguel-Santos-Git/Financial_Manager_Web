const login_button = document.getElementById("login_button");
const register_button = document.getElementById("register_button");

login_button.addEventListener("click", () => {
    window.location.href = "/login"
})

register_button.addEventListener("click", () => {
    window.location.href = "/register";
})