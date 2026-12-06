/* Language switcher & non-intrusive locale banner for nicerhythm.net/LocalTranslate (never redirects bots) */
(function () {
  var sel = document.getElementById("lt-lang-select");
  if (sel) {
    sel.addEventListener("change", function () {
      try { localStorage.setItem("lt_lang_pref", sel.value); } catch (e) {}
      if (sel.value && sel.value !== location.pathname) {
        location.href = sel.value;
      }
    });
  }

  var banner = document.getElementById("lt-lang-banner");
  if (!banner) return;
  try {
    if (sessionStorage.getItem("lt_banner_closed") === "1") return;
  } catch (e) {}

  var map = {};
  try { map = JSON.parse(banner.getAttribute("data-lang-map") || "{}"); } catch (e) { return; }

  function matchLang(tag) {
    if (!tag) return null;
    var low = tag.toLowerCase();
    if (low === "zh-tw" || low === "zh-hk" || low === "zh-mo" || low.indexOf("zh-hant") === 0) return "zh-Hant";
    if (low.indexOf("zh") === 0) return "zh-Hans";
    if (low === "es-mx") return "es-MX";
    if (low === "pt-br" || low === "pt") return "pt-BR";
    var short = low.split("-")[0];
    return map[short] ? short : null;
  }

  var navLangs = (navigator.languages && navigator.languages.length) ? navigator.languages : [navigator.language || ""];
  var target = null;
  for (var i = 0; i < navLangs.length; i++) {
    var m = matchLang(navLangs[i]);
    if (m && map[m]) { target = map[m]; break; }
  }
  if (!target) return;

  var a = banner.querySelector("a");
  var btn = banner.querySelector("button");
  if (a) { a.href = target.url; a.textContent = target.label; }
  banner.hidden = false;
  if (btn) {
    btn.addEventListener("click", function () {
      banner.hidden = true;
      try { sessionStorage.setItem("lt_banner_closed", "1"); } catch (e) {}
    });
  }
})();
