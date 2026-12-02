document.documentElement.classList.add("motion-ready");

const animatedElements = document.querySelectorAll(
  ".capability-band, .section-heading, .solution-card, .workflow-copy, .workflow-steps article, .trust-section, .faq-heading, .faq-list details, .final-cta"
);

if ("IntersectionObserver" in window) {
  const revealObserver = new IntersectionObserver((entries, observer) => {
    entries.forEach((entry) => {
      if (!entry.isIntersecting) return;
      entry.target.classList.add("is-visible");
      observer.unobserve(entry.target);
    });
  }, { threshold: 0.14, rootMargin: "0px 0px -36px 0px" });

  animatedElements.forEach((element, index) => {
    element.style.setProperty("--reveal-delay", `${(index % 4) * 85}ms`);
    revealObserver.observe(element);
  });
} else {
  animatedElements.forEach((element) => element.classList.add("is-visible"));
}
