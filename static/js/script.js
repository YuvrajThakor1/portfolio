/* =========================================================
   Developer Portfolio Interactivity
   - Dark / Light Theme Toggle
   - Mobile Navigation Drawer
   - Typing Role Animation
   - Scroll Reveal + Animated Skill Bars
   - Skill Category Filtering
   - Certificate Lightbox Modal
   - AJAX Contact Form Submission + Validation
   - Back-to-Top Button & Active Nav Highlight
   ========================================================= */

document.addEventListener("DOMContentLoaded", () => {
  initThemeToggle();
  initMobileNav();
  initTypingEffect();
  initScrollRevealAndSkills();
  initSkillFilters();
  initCertificateModal();
  initContactForm();
  initBackToTopAndActiveNav();
});

function initThemeToggle() {
  const root = document.documentElement;
  const toggleBtn = document.getElementById("themeToggle");
  const icon = document.getElementById("themeIcon");
  if (!toggleBtn || !icon) return;

  const syncIcon = (theme) => {
    icon.className = theme === "light" ? "fa-solid fa-moon" : "fa-solid fa-sun";
  };

  syncIcon(root.getAttribute("data-theme") || "dark");

  toggleBtn.addEventListener("click", () => {
    const current = root.getAttribute("data-theme") === "light" ? "light" : "dark";
    const next = current === "dark" ? "light" : "dark";
    root.setAttribute("data-theme", next);
    syncIcon(next);
    try {
      localStorage.setItem("portfolio-theme", next);
    } catch (err) {
      // Ignore storage failures in private browsing modes
    }
  });
}

function initMobileNav() {
  const menuBtn = document.getElementById("mobileMenuToggle");
  const navLinks = document.getElementById("navLinks");
  if (!menuBtn || !navLinks) return;

  const closeMenu = () => {
    navLinks.classList.remove("open");
    menuBtn.setAttribute("aria-expanded", "false");
    const icon = menuBtn.querySelector("i");
    if (icon) icon.className = "fa-solid fa-bars";
  };

  menuBtn.addEventListener("click", () => {
    const isOpen = navLinks.classList.toggle("open");
    menuBtn.setAttribute("aria-expanded", String(isOpen));
    const icon = menuBtn.querySelector("i");
    if (icon) icon.className = isOpen ? "fa-solid fa-xmark" : "fa-solid fa-bars";
  });

  navLinks.querySelectorAll("a").forEach((link) => {
    link.addEventListener("click", closeMenu);
  });

  document.addEventListener("click", (event) => {
    if (!navLinks.classList.contains("open")) return;
    if (!navLinks.contains(event.target) && !menuBtn.contains(event.target)) {
      closeMenu();
    }
  });

  document.addEventListener("keydown", (event) => {
    if (event.key === "Escape") closeMenu();
  });

  window.addEventListener("resize", () => {
    if (window.innerWidth > 1024) closeMenu();
  });
}

function initTypingEffect() {
  const target = document.getElementById("typedText");
  if (!target) return;

  let roles = ["Web Developer", "Python Developer"];
  try {
    const parsed = JSON.parse(target.getAttribute("data-roles") || "[]");
    if (Array.isArray(parsed) && parsed.length > 0) {
      roles = parsed;
    }
  } catch (err) {
    // Fallback to default roles
  }

  let roleIdx = 0;
  let charIdx = roles[0].length;
  let isDeleting = true;

  const tick = () => {
    const currentWord = roles[roleIdx];
    if (isDeleting) {
      charIdx -= 1;
    } else {
      charIdx += 1;
    }

    target.textContent = currentWord.slice(0, charIdx);

    let delay = isDeleting ? 48 : 85;
    if (!isDeleting && charIdx === currentWord.length) {
      delay = 1600;
      isDeleting = true;
    } else if (isDeleting && charIdx === 0) {
      isDeleting = false;
      roleIdx = (roleIdx + 1) % roles.length;
      delay = 320;
    }

    window.setTimeout(tick, delay);
  };

  window.setTimeout(tick, 1400);
}

function initScrollRevealAndSkills() {
  const revealItems = document.querySelectorAll(".reveal");
  const progressBars = document.querySelectorAll(".progress-fill");

  if (!("IntersectionObserver" in window)) {
    revealItems.forEach((el) => el.classList.add("in-view"));
    progressBars.forEach((bar) => {
      bar.style.width = `${bar.dataset.width || 0}%`;
    });
    return;
  }

  const observer = new IntersectionObserver(
    (entries) => {
      entries.forEach((entry) => {
        if (!entry.isIntersecting) return;
        entry.target.classList.add("in-view");

        entry.target.querySelectorAll(".progress-fill").forEach((bar) => {
          bar.style.width = `${bar.dataset.width || 0}%`;
        });
        observer.unobserve(entry.target);
      });
    },
    { threshold: 0.14 }
  );

  revealItems.forEach((el) => observer.observe(el));
}

function initSkillFilters() {
  const buttons = document.querySelectorAll(".filter-btn");
  const cards = document.querySelectorAll(".skill-card");
  if (!buttons.length || !cards.length) return;

  buttons.forEach((btn) => {
    btn.addEventListener("click", () => {
      buttons.forEach((b) => b.classList.remove("active"));
      btn.classList.add("active");

      const filter = btn.dataset.filter || "all";
      cards.forEach((card) => {
        const match = filter === "all" || card.dataset.category === filter;
        card.classList.toggle("is-hidden", !match);
        if (match) {
          card.classList.add("in-view");
          const bar = card.querySelector(".progress-fill");
          if (bar) bar.style.width = `${bar.dataset.width || 0}%`;
        }
      });
    });
  });
}

function initCertificateModal() {
  const modal = document.getElementById("certModal");
  const modalImg = document.getElementById("certModalImg");
  const modalTitle = document.getElementById("certModalTitle");
  const closeBtn = document.getElementById("certModalClose");
  const backdrop = document.getElementById("certModalBackdrop");

  if (!modal || !modalImg || !modalTitle) return;

  const openModal = (src, title) => {
    modalImg.src = src;
    modalImg.alt = title;
    modalTitle.textContent = title;
    modal.classList.remove("hidden");
  };

  const closeModal = () => {
    modal.classList.add("hidden");
    modalImg.src = "";
  };

  document.querySelectorAll(".cert-image-btn").forEach((btn) => {
    btn.addEventListener("click", () => {
      openModal(btn.dataset.certSrc || "", btn.dataset.certTitle || "Certificate Preview");
    });
  });

  if (closeBtn) closeBtn.addEventListener("click", closeModal);
  if (backdrop) backdrop.addEventListener("click", closeModal);
  document.addEventListener("keydown", (e) => {
    if (e.key === "Escape" && !modal.classList.contains("hidden")) {
      closeModal();
    }
  });
}

function initContactForm() {
  const form = document.getElementById("contactForm");
  const feedback = document.getElementById("contactFeedback");
  const submitBtn = document.getElementById("contactSubmitBtn");
  if (!form || !feedback || !submitBtn) return;

  const showFeedback = (message, isSuccess) => {
    feedback.textContent = message;
    feedback.classList.remove("hidden", "alert-success", "alert-error");
    feedback.classList.add(isSuccess ? "alert-success" : "alert-error");
  };

  form.addEventListener("submit", async (e) => {
    e.preventDefault();

    const name = form.name.value.trim();
    const email = form.email.value.trim();
    const subject = form.subject.value.trim();
    const message = form.message.value.trim();

    if (name.length < 2) {
      showFeedback("Please enter your name (at least 2 characters).", false);
      return;
    }
    if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) {
      showFeedback("Please enter a valid email address.", false);
      return;
    }
    if (subject.length < 3) {
      showFeedback("Please enter a subject (at least 3 characters).", false);
      return;
    }
    if (message.length < 10) {
      showFeedback("Please write a message of at least 10 characters.", false);
      return;
    }

    const originalHtml = submitBtn.innerHTML;
    submitBtn.disabled = true;
    submitBtn.innerHTML = '<i class="fa-solid fa-spinner fa-spin"></i><span>Sending...</span>';

    try {
      const response = await fetch(form.action, {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
          Accept: "application/json",
          "X-Requested-With": "XMLHttpRequest",
        },
        body: JSON.stringify({
          name,
          email,
          subject,
          message,
          website: form.website ? form.website.value : "",
        }),
      });

      const data = await response.json();
      if (!response.ok || !data.ok) {
        showFeedback(data.message || "Unable to send message. Please check your input.", false);
        return;
      }

      showFeedback(data.message, true);
      form.reset();
    } catch (err) {
      showFeedback("Network error occurred. Please try again in a moment.", false);
    } finally {
      submitBtn.disabled = false;
      submitBtn.innerHTML = originalHtml;
    }
  });
}

function initBackToTopAndActiveNav() {
  const backBtn = document.getElementById("backToTop");
  const navLinks = document.querySelectorAll(".nav-link");
  const sections = document.querySelectorAll("main section[id]");

  window.addEventListener(
    "scroll",
    () => {
      if (backBtn) {
        backBtn.classList.toggle("visible", window.scrollY > 380);
      }

      let currentId = "";
      sections.forEach((sec) => {
        const top = sec.offsetTop - 130;
        if (window.scrollY >= top) {
          currentId = sec.getAttribute("id") || "";
        }
      });

      if (currentId) {
        navLinks.forEach((link) => {
          const href = link.getAttribute("href") || "";
          link.classList.toggle("active", href.endsWith(`#${currentId}`));
        });
      }
    },
    { passive: true }
  );

  if (backBtn) {
    backBtn.addEventListener("click", () => {
      window.scrollTo({ top: 0, behavior: "smooth" });
    });
  }
}
