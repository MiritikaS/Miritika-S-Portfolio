const slideButtons = document.querySelectorAll("[data-slide]");
const projectSlides = document.querySelectorAll("[data-project-slide]");

function setActiveSlide(id) {
  slideButtons.forEach((button) => {
    button.classList.toggle("is-active", button.dataset.slide === id);
  });
}

slideButtons.forEach((button) => {
  button.addEventListener("click", () => {
    document.getElementById(button.dataset.slide)?.scrollIntoView({ behavior: "smooth", block: "start" });
    setActiveSlide(button.dataset.slide);
  });
});

const slideObserver = new IntersectionObserver(
  (entries) => {
    entries.forEach((entry) => {
      if (entry.isIntersecting) {
        setActiveSlide(entry.target.id);
      }
    });
  },
  { threshold: 0.38 }
);

projectSlides.forEach((slide) => slideObserver.observe(slide));
setActiveSlide("loan");

const revealObserver = new IntersectionObserver(
  (entries) => {
    entries.forEach((entry) => {
      if (entry.isIntersecting) {
        entry.target.classList.add("is-visible");
      }
    });
  },
  { threshold: 0.12 }
);

document.querySelectorAll(".proof-grid article, .project-slide, .stack-grid div, .contact-grid a").forEach((item) => {
  item.classList.add("reveal");
  revealObserver.observe(item);
});

document.querySelector(".top-button")?.addEventListener("click", () => {
  window.scrollTo({ top: 0, behavior: "smooth" });
});
