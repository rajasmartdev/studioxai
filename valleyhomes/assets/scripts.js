document.addEventListener("DOMContentLoaded", function () {
  // Load Header
  fetch("header.html")
    .then(response => response.text())
    .then(data => {
      const headerPlaceholder = document.getElementById("header-placeholder");
      headerPlaceholder.innerHTML = data;

      // Get current file name (defaults to index.html on root URL "/")
      const currentPage = window.location.pathname.split("/").pop() || "index.html";

      headerPlaceholder.querySelectorAll(".navbar-nav .nav-link").forEach(link => {
        const linkPage = link.getAttribute("href").split("/").pop();
        if (linkPage === currentPage) {
          link.classList.add("active");
          link.setAttribute("aria-current", "page");
        }
      });
    });

  // Load Footer
  fetch("footer.html")
    .then(response => response.text())
    .then(data => {
      document.getElementById("footer-placeholder").innerHTML = data;
    });
});
