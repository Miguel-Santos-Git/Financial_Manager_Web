import { create_pop_up } from "./pop-up.js"

const form = document.getElementById("register_form");

form.addEventListener("submit", (event) => {
    event.preventDefault();
    const email = document.getElementById("email").value;
    const user_name = document.getElementById("user_name").value;
    const password = document.getElementById("password").value;
    const c_password = document.getElementById("c_password").value;

    if (password != c_password) {
        create_pop_up("Password Error!", "The passwords must be the same!");
    };

    if (password.length <8){
        create_pop_up("Password Error!", "The password must be at least 8 characters long.")
    };

    if (user_name.length < 3){
        create_pop_up("Password Error!", "The user name must be at least 3 characters long.")
    }
});
