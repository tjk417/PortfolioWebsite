// Dark-mode toggle. Saves the choice so it sticks across visits.
// (The small script in index.html's <head> applies the saved choice on page load.)

(function () {
  var button = document.getElementById("theme-toggle");
  if (!button) return;

  function currentTheme() {
    // An explicit choice wins; otherwise fall back to the system setting.
    var saved = document.documentElement.dataset.theme;
    if (saved) return saved;
    return window.matchMedia("(prefers-color-scheme: dark)").matches ? "dark" : "light";
  }

  button.addEventListener("click", function () {
    var next = currentTheme() === "dark" ? "light" : "dark";
    document.documentElement.dataset.theme = next;
    try {
      localStorage.setItem("theme", next);
    } catch (e) {
      // Storage can be blocked (e.g. some private modes); the toggle still works for this visit.
    }
  });
})();