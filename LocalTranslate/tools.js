/* Zero-dependency browser-local interactive calculators for LocalTranslate */
(function () {
  function initMlxCalc() {
    var root = document.getElementById("lt-mlx-calc");
    if (!root) return;
    var chipEl = document.getElementById("lt-chip");
    var ramEl = document.getElementById("lt-ram");
    var goalEl = document.getElementById("lt-goal");

    var modelEl = document.getElementById("lt-out-model");
    var noteEl = document.getElementById("lt-out-note");
    var ramOutEl = document.getElementById("lt-out-ram");
    var speedEl = document.getElementById("lt-out-speed");
    var ttftEl = document.getElementById("lt-out-ttft");
    var headEl = document.getElementById("lt-out-headroom");
    var barEl = document.getElementById("lt-ram-bar");

    // Memory bandwidth multiplier per Apple Silicon tier (relative to M1 Base ~68 GB/s)
    var bwFactor = {
      "m1": 1.0, "m1-pro": 2.4, "m1-max": 4.2,
      "m2": 1.4, "m2-pro": 2.6, "m2-max": 4.4,
      "m3": 1.5, "m3-pro": 2.2, "m3-max": 4.5,
      "m4": 1.75, "m4-pro": 3.4, "m4-max": 5.2
    };

    var models = {
      hymt: {
        name: "Hy-MT2 1.8B · 4-bit (MLX)",
        ramGb: 1.3,
        diskGb: "~1.1 GB",
        baseTok: 58,
        baseTtft: 140,
        note: "Ultra-lightweight starter model curated in LocalTranslate. Ideal for instant bilingual web browsing with minimal RAM footprint."
      },
      tg4b: {
        name: "TranslateGemma 4B · 4-bit (MLX)",
        ramGb: 2.9,
        diskGb: "~2.6 GB",
        baseTok: 34,
        baseTtft: 220,
        note: "Sweet spot for dedicated multilingual translation across 49 languages. Crisp accuracy with fast streaming on 8GB–16GB Macs."
      },
      qwen7b: {
        name: "Qwen / 7B–8B Instruct · 4-bit (MLX)",
        ramGb: 5.2,
        diskGb: "~4.6 GB",
        baseTok: 19,
        baseTtft: 340,
        note: "Rich contextual nuance for technical docs, CJK/European prose, and custom prompt templates on 16GB+ Macs."
      },
      large14b: {
        name: "14B+ Multilingual · 4-bit (Custom HF MLX)",
        ramGb: 9.2,
        diskGb: "~8.4 GB",
        baseTok: 11,
        baseTtft: 490,
        note: "Near-cloud nuance for long documents and nuanced technical terminology; importable directly via LocalTranslate Pro."
      }
    };

    function update() {
      var chip = chipEl.value;
      var ram = parseInt(ramEl.value, 10) || 16;
      var goal = goalEl.value;
      var mult = bwFactor[chip] || 1.5;

      var pick = models.tg4b;
      if (ram <= 8) {
        pick = goal === "fast" ? models.hymt : models.tg4b;
      } else if (ram <= 16) {
        if (goal === "fast") pick = models.hymt;
        else if (goal === "balanced") pick = models.tg4b;
        else pick = models.qwen7b;
      } else {
        if (goal === "fast") pick = models.hymt;
        else if (goal === "balanced") pick = models.qwen7b;
        else pick = models.large14b;
      }

      var loTok = Math.round(pick.baseTok * mult * 0.85);
      var hiTok = Math.round(pick.baseTok * mult * 1.15);
      var ttft = Math.max(60, Math.round(pick.baseTtft / Math.sqrt(mult)));
      var usable = Math.max(2, ram - 4.0);
      var freeAfter = Math.max(0.5, usable - pick.ramGb);
      var pct = Math.min(95, Math.round(((pick.ramGb + 4.0) / ram) * 100));

      modelEl.textContent = pick.name;
      noteEl.textContent = pick.note;
      ramOutEl.textContent = pick.ramGb.toFixed(1) + " GB RAM (" + pick.diskGb + " disk)";
      speedEl.textContent = loTok + " – " + hiTok + " tok/s";
      ttftEl.textContent = "~" + ttft + " ms";
      headEl.textContent = "~" + freeAfter.toFixed(1) + " GB free for apps & browser";
      barEl.style.width = pct + "%";
    }

    chipEl.addEventListener("change", update);
    ramEl.addEventListener("change", update);
    goalEl.addEventListener("change", update);
    update();
  }

  function initCostCalc() {
    var root = document.getElementById("lt-cost-calc");
    if (!root) return;
    var pagesEl = document.getElementById("lt-pages");
    var wordsEl = document.getElementById("lt-words");
    var provEl = document.getElementById("lt-provider");
    var pagesVal = document.getElementById("lt-pages-val");
    var wordsVal = document.getElementById("lt-words-val");

    var dailyTokEl = document.getElementById("lt-out-tokens");
    var annualCloudEl = document.getElementById("lt-out-cloud");
    var freeCovEl = document.getElementById("lt-out-free");
    var saveEl = document.getElementById("lt-out-save");

    // Approximate effective USD cost per 1M output tokens (incl. input + output or char-based DeepL)
    var ratePer1MTok = {
      "deepl": 120.0,     // DeepL API Pro ~$25 / 1M chars (~4-5 chars/token => ~$100-125 per 1M tokens)
      "gpt4o": 15.0,      // GPT-4o / Claude Sonnet combined input+output per 1M output tokens
      "gpt4omini": 1.2    // GPT-4o-mini / DeepSeek budget tier combined
    };

    function update() {
      var pages = parseInt(pagesEl.value, 10) || 20;
      var words = parseInt(wordsEl.value, 10) || 900;
      var prov = provEl.value;

      pagesVal.textContent = pages;
      wordsVal.textContent = words.toLocaleString();

      // ~1.35 output tokens per English word
      var dailyTokens = Math.round(pages * words * 1.35);
      var annualTokens = dailyTokens * 365;
      var annualUsd = (annualTokens / 1000000) * (ratePer1MTok[prov] || 15.0);
      var freePct = Math.min(100, Math.round((18888 / Math.max(1, dailyTokens)) * 100));

      dailyTokEl.textContent = dailyTokens.toLocaleString() + " tok/day";
      annualCloudEl.textContent = "$" + annualUsd.toFixed(annualUsd < 10 ? 2 : 0) + " / yr";
      freeCovEl.textContent = freePct >= 100 ? "100% Free (fits daily 18,888 quota)" : freePct + "% covered by Free tier";
      saveEl.textContent = "$" + annualUsd.toFixed(annualUsd < 10 ? 2 : 0) + " / yr in cloud API fees";
    }

    pagesEl.addEventListener("input", update);
    wordsEl.addEventListener("input", update);
    provEl.addEventListener("change", update);
    update();
  }

  document.addEventListener("DOMContentLoaded", function () {
    initMlxCalc();
    initCostCalc();
  });
})();
