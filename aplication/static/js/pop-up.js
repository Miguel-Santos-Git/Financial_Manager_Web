export function create_pop_up(title, msg) {
    const base = document.createElement("div");
    const head = document.createElement("h3");
    const content = document.createElement("p");
    const close_b = document.createElement("button");

    base.classList.add("pop-up_base");
    head.classList.add("pop-up_head");
    content.classList.add("pop-up_content");
    close_b.classList.add("pop-up_button");

    base.append(head, content, close_b);

    head.textContent = title;
    content.textContent = msg;
    close_b.textContent = "X";

    document.body.appendChild(base)

    requestAnimationFrame(() => {
        base.style.top = "80px";
    });

    close_b.addEventListener("click", () => {
        requestAnimationFrame(() => {
            base.style.top = "-200px";
        });

        setTimeout(() => {base.remove();}, 500);
    });
}