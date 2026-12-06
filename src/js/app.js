"use strict";

(() => {
  const DEFAULT_LOCALE = "en";
  const STORAGE_KEY = "tsis01-language";
  const LOCALES = ["kk", "ru", "en"];
  const hasLocale = (value) => LOCALES.includes(value);
  const content = typeof SITE_CONTENT === "object" && SITE_CONTENT !== null ? SITE_CONTENT : {};

  const languageButtons = Array.from(document.querySelectorAll("[data-language]"));
  const menuButton = document.querySelector('[data-testid="menu"]');
  const navigation = document.getElementById("primary-navigation");
  const descriptionMeta = document.querySelector('meta[name="description"]');

  if (!Object.prototype.hasOwnProperty.call(content, DEFAULT_LOCALE)) {
    return;
  }

  document.documentElement.classList.add("js-enabled");

  function readSavedLocale() {
    try {
      const savedLocale = window.localStorage.getItem(STORAGE_KEY);
      return hasLocale(savedLocale) && Object.prototype.hasOwnProperty.call(content, savedLocale)
        ? savedLocale
        : DEFAULT_LOCALE;
    } catch (_error) {
      return DEFAULT_LOCALE;
    }
  }

  function writeSavedLocale(locale) {
    try {
      window.localStorage.setItem(STORAGE_KEY, locale);
    } catch (_error) {
      // Language selection still works for this view if browser storage is blocked.
    }
  }

  function renderList(element, values) {
    if (!Array.isArray(values)) {
      return;
    }

    const fragment = document.createDocumentFragment();
    values.forEach((value) => {
      const item = document.createElement("li");
      item.textContent = String(value);
      fragment.appendChild(item);
    });
    element.replaceChildren(fragment);
  }

  function render(locale) {
    const selectedLocale = hasLocale(locale) && Object.prototype.hasOwnProperty.call(content, locale)
      ? locale
      : DEFAULT_LOCALE;
    const messages = content[selectedLocale];

    document.documentElement.lang = selectedLocale;
    document.title = messages.title;
    if (descriptionMeta) {
      descriptionMeta.setAttribute("content", messages.description);
    }

    document.querySelectorAll("[data-i18n]").forEach((element) => {
      const key = element.getAttribute("data-i18n");
      if (typeof messages[key] === "string") {
        element.textContent = messages[key];
      }
    });

    document.querySelectorAll("[data-i18n-aria]").forEach((element) => {
      const key = element.getAttribute("data-i18n-aria");
      if (typeof messages[key] === "string") {
        element.setAttribute("aria-label", messages[key]);
      }
    });

    document.querySelectorAll("[data-list]").forEach((element) => {
      const key = element.getAttribute("data-list");
      renderList(element, messages[key]);
    });

    languageButtons.forEach((button) => {
      const isSelected = button.getAttribute("data-language") === selectedLocale;
      button.setAttribute("aria-pressed", String(isSelected));
      button.classList.toggle("is-active", isSelected);
      const targetLocale = button.getAttribute("data-language");
      const targetLabelKey = `languageName${targetLocale[0].toUpperCase()}${targetLocale.slice(1)}`;
      if (typeof messages[targetLabelKey] === "string") {
        button.setAttribute("aria-label", messages[targetLabelKey]);
      }
      button.lang = targetLocale;
    });

    if (menuButton) {
      const menuKey = menuButton.getAttribute("aria-expanded") === "true" ? "menuClose" : "menuOpen";
      const menuLabel = messages[menuKey];
      const visibleLabel = menuButton.querySelector("[data-menu-label]");
      if (visibleLabel) {
        visibleLabel.textContent = menuLabel;
      }
      menuButton.setAttribute("aria-label", menuLabel);
    }
  }

  function setMenuOpen(isOpen) {
    if (!menuButton || !navigation) {
      return;
    }
    navigation.classList.toggle("is-open", isOpen);
    menuButton.setAttribute("aria-expanded", String(isOpen));
    const messages = content[document.documentElement.lang] || content[DEFAULT_LOCALE];
    const labelKey = isOpen ? "menuClose" : "menuOpen";
    const label = messages[labelKey];
    const visibleLabel = menuButton.querySelector("[data-menu-label]");
    if (visibleLabel) {
      visibleLabel.textContent = label;
    }
    menuButton.setAttribute("aria-label", label);
  }

  function setCurrentNavigation(targetId) {
    if (!navigation) {
      return;
    }
    navigation.querySelectorAll("a[href^='#']").forEach((link) => {
      if (link.getAttribute("href") === `#${targetId}`) {
        link.setAttribute("aria-current", "location");
      } else {
        link.removeAttribute("aria-current");
      }
    });
  }

  languageButtons.forEach((button) => {
    button.addEventListener("click", () => {
      const requestedLocale = button.getAttribute("data-language");
      if (!hasLocale(requestedLocale) || !Object.prototype.hasOwnProperty.call(content, requestedLocale)) {
        return;
      }
      render(requestedLocale);
      writeSavedLocale(requestedLocale);
    });
  });

  if (menuButton && navigation) {
    menuButton.addEventListener("click", () => {
      const isOpen = menuButton.getAttribute("aria-expanded") === "true";
      setMenuOpen(!isOpen);
    });

    navigation.addEventListener("click", (event) => {
      const link = event.target.closest("a[href^='#']");
      if (!link) {
        return;
      }
      const targetId = link.getAttribute("href").slice(1);
      setCurrentNavigation(targetId);
      setMenuOpen(false);
      const destination = document.getElementById(targetId);
      if (destination) {
        destination.focus();
      }
    });

    document.addEventListener("keydown", (event) => {
      if (event.key === "Escape" && menuButton.getAttribute("aria-expanded") === "true") {
        setMenuOpen(false);
        menuButton.focus();
      }
    });
  }

  const initialLocale = readSavedLocale();
  render(initialLocale);

  const sectionObserverAvailable = "IntersectionObserver" in window;
  if (sectionObserverAvailable && navigation) {
    const sectionObserver = new IntersectionObserver((entries) => {
      const visibleEntries = entries
        .filter((entry) => entry.isIntersecting)
        .sort((first, second) => second.intersectionRatio - first.intersectionRatio);
      if (visibleEntries.length > 0) {
        setCurrentNavigation(visibleEntries[0].target.id);
      }
    }, { rootMargin: "-18% 0px -68% 0px", threshold: [0, 0.25, 0.5, 0.75, 1] });

    document.querySelectorAll("[data-section]").forEach((section) => sectionObserver.observe(section));
  } else {
    const initialTarget = document.getElementById(window.location.hash.slice(1)) || document.getElementById("intro");
    if (initialTarget) {
      setCurrentNavigation(initialTarget.id);
    }
  }
})();
