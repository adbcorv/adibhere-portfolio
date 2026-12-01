
document.addEventListener("DOMContentLoaded", function () {

    // MOBILE NAVIGATION
    const menuToggle = document.getElementById("menuToggle");
    const navLinks = document.getElementById("navLinks");

    if (menuToggle && navLinks) {

        menuToggle.addEventListener("click", function () {
            navLinks.classList.toggle("active");
        });

        navLinks.querySelectorAll("a").forEach(function (link) {
            link.addEventListener("click", function () {
                navLinks.classList.remove("active");
            });
        });

        document.addEventListener("click", function (event) {
            if (
                !menuToggle.contains(event.target) &&
                !navLinks.contains(event.target)
            ) {
                navLinks.classList.remove("active");
            }
        });
    }


    // SCROLL REVEAL
    const elements = document.querySelectorAll(
        ".section-heading, .about-grid, .project-card, .skills-content, .experience-item, .contact-card"
    );

    elements.forEach(function (element) {
        element.classList.add("reveal");
    });

    const observer = new IntersectionObserver(function (entries) {
        entries.forEach(function (entry) {
            if (entry.isIntersecting) {
                entry.target.classList.add("visible");
                observer.unobserve(entry.target);
            }
        });
    }, {
        threshold: 0.12
    });

    elements.forEach(function (element) {
        observer.observe(element);
    });


    // TRIPLE CLICK LOGO TO OPEN ADMIN LOGIN
    const logo = document.querySelector("[data-admin-trigger]");

    let clickCount = 0;
    let clickTimer;

    if (logo) {
        logo.addEventListener("click", function (event) {

            clickCount++;

            clearTimeout(clickTimer);

            clickTimer = setTimeout(function () {
                clickCount = 0;
            }, 700);

            if (clickCount === 3) {
                event.preventDefault();
                window.location.href = "/login";
            }
        });
    }

});
