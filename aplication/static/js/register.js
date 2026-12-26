import { create_pop_up } from "./pop-up.js"

const form = document.getElementById("register_form");

form.addEventListener("submit", async (event) => {
    event.preventDefault();
    const email = document.getElementById("email").value;
    const user_name = document.getElementById("user_name").value;
    const password = document.getElementById("password").value;
    const c_password = document.getElementById("c_password").value;

    if (password != c_password) {
        create_pop_up("Password Error!", "The passwords must be the same!");
        return;
    };

    if (password.length <8){
        create_pop_up("Password Error!", "The password must be at least 8 characters long.")
        return;
    };

    if (user_name.length < 3){
        create_pop_up("Password Error!", "The user name must be at least 3 characters long.")
        return;
    };

    const response = await fetch("/check_user", {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({
            user_name: user_name,
            email: email
        }),
    }); // return a object with if avaliable user name and email, if passport is correct too

    const data = await response.json();
    
    if (!data.email_available){
        create_pop_up("Email Error!", "The email is already in use.");
        return;
    };

    if (!data.username_available){
        create_pop_up("Username Error!", "The username is already in use.");
        return;
    };

    const submit_response = await fetch("/register/submit", {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({
            user_name: user_name,
            email: email,
            password: password
        })
    });

    const submit_data = await submit_response.json();

    if (submit_response.ok && submit_data.success) {
        window.location.href = submit_data.redirect;
    } else {
        create_pop_up("Registration Error!", submit_data.message || "Something went wrong.");
    }
});
