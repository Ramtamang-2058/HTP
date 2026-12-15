(() => {
  const year = document.getElementById("year");
  if (year) {
    year.textContent = String(new Date().getFullYear());
  }

  const toggle = document.querySelector(".nav-toggle");
  const mobileNav = document.getElementById("mobile-nav");

  if (toggle && mobileNav) {
    const closeMenu = () => {
      mobileNav.hidden = true;
      toggle.setAttribute("aria-expanded", "false");
    };

    toggle.addEventListener("click", () => {
      const isOpen = toggle.getAttribute("aria-expanded") === "true";
      if (isOpen) {
        closeMenu();
        return;
      }
      mobileNav.hidden = false;
      toggle.setAttribute("aria-expanded", "true");
    });

    mobileNav.addEventListener("click", (event) => {
      if (event.target.closest("a")) {
        closeMenu();
      }
    });

    document.addEventListener("keydown", (event) => {
      if (event.key === "Escape") {
        closeMenu();
      }
    });
  }

  const storyTrack = document.querySelector("[data-stories]");
  document.querySelectorAll("[data-scroll]").forEach((button) => {
    button.addEventListener("click", () => {
      if (!storyTrack) {
        return;
      }
      const distance = Math.min(storyTrack.clientWidth * 0.8, 360);
      const direction = Number(button.dataset.scroll);
      storyTrack.scrollBy({
        left: direction * distance,
        behavior: window.matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth",
      });
    });
  });

  document.querySelectorAll("[data-video]").forEach((link) => {
    const video = link.querySelector("video");
    if (!video) {
      return;
    }

    video.addEventListener("ended", () => {
      link.classList.remove("is-playing");
    });

    video.addEventListener("pause", () => {
      link.classList.remove("is-playing");
    });

    link.addEventListener("click", (event) => {
      event.preventDefault();

      if (!video.paused) {
        video.pause();
        return;
      }

      if (!video.getAttribute("src")) {
        video.setAttribute("src", video.dataset.src || link.getAttribute("href") || "");
        video.load();
      }

      const playback = video.play();
      if (playback && typeof playback.catch === "function") {
        playback.catch(() => {
          window.location.href = link.getAttribute("href");
        });
      }
    });
  });
})();
