import { create_pop_up } from "./pop-up.js"

const form = document.getElementById("login_form");
form.addEventListener("submit", async (event) => {
    event.preventDefault();
    const identify = document.getElementById("identify").value;
    const password = document.getElementById("password").value;
    
    const response = await fetch("/check_user", {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({
            user_name: identify,
            email: identify,
            password: password
        }),
    }); // return a object with if avaliable user name and avaliable email, if passport is correct too

    const data = await response.json();

    if ((!data.user_name || !data.email) && data.password) {
        create_pop_up("Form Error!", "The identidy or password is incorrect.")
        return;
    };

    const submit_response = await fetch("/login/submit", {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({
            user_name: identify,
            email: identify,
            password: password
        })
    });

    const submit_data = await submit_response.json();

    if (submit_response.ok && submit_data.success) {
        window.location.href = submit_data.redirect;
    } else {
        create_pop_up("Registration Error!", submit_data.message || "Some information it's wrong, try check your password.");
    }
})