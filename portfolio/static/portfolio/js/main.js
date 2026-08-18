const menuButton = document.querySelector(".menu-button");
const navigation = document.querySelector(".nav");

if (menuButton && navigation) {
    menuButton.addEventListener("click", () => {
        const isOpen =
            menuButton.getAttribute("aria-expanded") === "true";

        menuButton.setAttribute(
            "aria-expanded",
            String(!isOpen)
        );

        navigation.classList.toggle("is-open");
    });
}

document.querySelectorAll(".nav a").forEach((link) => {
    link.addEventListener("click", () => {
        navigation?.classList.remove("is-open");

        menuButton?.setAttribute(
            "aria-expanded",
            "false"
        );
    });
});

const observer = new IntersectionObserver(
    (entries) => {
        entries.forEach((entry) => {
            if (entry.isIntersecting) {
                entry.target.classList.add("is-visible");
                observer.unobserve(entry.target);
            }
        });
    },
    {
        threshold: 0.12,
    }
);

document.querySelectorAll(".reveal").forEach((element) => {
    observer.observe(element);
});