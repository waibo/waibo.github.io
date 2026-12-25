/**
 * Tool 1: Online .cube / .xmp 3D LUT Photo Previewer
 * Auto-loads sample photo + 14 built-in LUT Camera film looks, supports custom .cube / .xmp & user photos.
 */
(function () {
  "use strict";

  document.addEventListener("DOMContentLoaded", function () {
    var root = document.getElementById("lut-preview-tool");
    if (!root || !window.LUTEngine) return;

    var E = window.LUTEngine;
    var i18n = {};
    try {
      i18n = JSON.parse(document.getElementById("lut-tool-i18n").textContent || "{}");
    } catch (e) {}

    var canvas = document.getElementById("lp-canvas");
    var ctx = canvas.getContext("2d", { willReadFrequently: true });
    var histCanvas = document.getElementById("lp-hist");
    var photoInput = document.getElementById("lp-photo-input");
    var lutInput = document.getElementById("lp-lut-input");
    var strengthSlider = document.getElementById("lp-strength");
    var strengthVal = document.getElementById("lp-strength-val");
    var splitSlider = document.getElementById("lp-split");
    var splitVal = document.getElementById("lp-split-val");
    var presetsWrap = document.getElementById("lp-presets");
    var statusEl = document.getElementById("lp-status");
    var downloadBtn = document.getElementById("lp-download");
    var holdBtn = document.getElementById("lp-hold");
    var resetBtn = document.getElementById("lp-reset-sample");
    var upsellBanner = document.getElementById("lp-result-cta");

    function filterLabel(key, fallback) {
      return (i18n.filterNames && i18n.filterNames[key]) || fallback;
    }

    var fullImage = null;
    var previewSrc = null;
    var previewDst = null;
    var currentCube = E.bakeRecipe("vivid", 33);
    var currentKey = "vivid";
    var currentName = filterLabel("vivid", "Vivid Slide");
    var holdingOriginal = false;

    function setStatus(msg, isError) {
      statusEl.textContent = msg;
      statusEl.className = "pb-exif-banner " + (isError ? "warn" : "ok");
    }

    function renderPreview() {
      if (!previewSrc) return;
      var strength = holdingOriginal ? 0 : Number(strengthSlider.value) / 100;
      var splitRatio = holdingOriginal ? 1 : Number(splitSlider.value) / 100;
      E.applyCubeToImageData(previewSrc, previewDst, currentCube, strength, splitRatio);
      ctx.putImageData(previewDst, 0, 0);

      // Draw crisp split divider line when comparing
      if (!holdingOriginal && splitRatio > 0.01 && splitRatio < 0.99) {
        var sx = Math.round(canvas.width * splitRatio);
        ctx.save();
        ctx.strokeStyle = "rgba(255,255,255,0.9)";
        ctx.lineWidth = Math.max(2, Math.round(canvas.width / 350));
        ctx.beginPath();
        ctx.moveTo(sx, 0);
        ctx.lineTo(sx, canvas.height);
        ctx.stroke();
        ctx.restore();
      }
      E.drawHistogram(histCanvas, previewDst);
    }

    function loadImageObj(img, label) {
      fullImage = img;
      var maxDim = 960;
      var scale = Math.min(1, maxDim / Math.max(img.naturalWidth, img.naturalHeight));
      var w = Math.max(1, Math.round(img.naturalWidth * scale));
      var h = Math.max(1, Math.round(img.naturalHeight * scale));
      canvas.width = w;
      canvas.height = h;
      ctx.drawImage(img, 0, 0, w, h);
      previewSrc = ctx.getImageData(0, 0, w, h);
      previewDst = ctx.createImageData(w, h);
      renderPreview();
      if (label) {
        setStatus((i18n.photoLoaded || "Photo loaded: {name}").replace("{name}", label), false);
      }
    }

    function loadSamplePhoto() {
      var img = new Image();
      img.crossOrigin = "anonymous";
      img.onload = function () {
        loadImageObj(img, null);
        setStatus((i18n.readyStatus || "Active LUT: {name} (33³ · 100% local)").replace("{name}", currentName), false);
      };
      img.src = root.getAttribute("data-sample");
    }

    // Build 14 built-in look chips
    function renderPresetChips() {
      presetsWrap.innerHTML = "";
      E.BUILTIN_FILTERS.forEach(function (f) {
        var label = filterLabel(f.key, f.name);
        var btn = document.createElement("button");
        btn.type = "button";
        btn.className = "lut-chip" + (f.key === currentKey ? " active" : "");
        btn.textContent = label;
        btn.addEventListener("click", function () {
          currentKey = f.key;
          currentCube = E.bakeRecipe(f.key, 33);
          currentName = label;
          renderPresetChips();
          setStatus((i18n.readyStatus || "Active LUT: {name} (33³ · 100% local)").replace("{name}", currentName), false);
          renderPreview();
        });
        presetsWrap.appendChild(btn);
      });
    }

    async function handleLUTFile(file) {
      if (!file) return;
      if (file.size > 25 * 1024 * 1024) {
        setStatus(i18n.fileTooLarge || "File exceeds 25 MB limit.", true);
        return;
      }
      var ext = (file.name.split(".").pop() || "").toLowerCase();
      try {
        var buf = await file.arrayBuffer();
        var text = E.decodeFileBuffer(buf);
        var parsed;
        if (ext === "xmp") {
          parsed = await E.parseXMP(text, file.name);
        } else if (ext === "cube") {
          parsed = E.parseCube(text, file.name);
        } else {
          setStatus(i18n.unsupportedLut || "Please select a .cube or Adobe .xmp LUT file.", true);
          return;
        }
        // Normalize to 33³ if non-standard domain or >33³ for fast preview
        var normalized = E.resampleCube(parsed, parsed.size > 33 ? 33 : parsed.size, parsed.domainMin, parsed.domainMax);
        currentCube = normalized;
        currentKey = "__custom__";
        currentName = parsed.title + " (" + parsed.size + "³ " + ext.toUpperCase() + ")";
        renderPresetChips();
        setStatus((i18n.lutLoaded || "Loaded custom LUT: {name} — 100% local").replace("{name}", currentName), false);
        if (upsellBanner) upsellBanner.hidden = false;
        renderPreview();
      } catch (err) {
        if (err && err.code === "XMP_NO_RGBTABLE") {
          setStatus(i18n.xmpSliderErr || "This .xmp is a Lightroom slider preset (no 3D RGBTable LUT inside). Export an Enhanced Profile with a 3D LUT or use a .cube file.", true);
        } else {
          setStatus((i18n.parseErr || "Could not parse LUT file: ") + (err && (err.detail || err.code) || "invalid format"), true);
        }
      }
    }

    function handlePhotoFile(file) {
      if (!file) return;
      var url = URL.createObjectURL(file);
      var img = new Image();
      img.onload = function () {
        URL.revokeObjectURL(url);
        loadImageObj(img, file.name);
        if (upsellBanner) upsellBanner.hidden = false;
      };
      img.onerror = function () {
        URL.revokeObjectURL(url);
        setStatus(i18n.photoErr || "Could not decode this image file. Try JPEG, PNG, or WebP.", true);
      };
      img.src = url;
    }

    // Drag & drop anywhere on the stage or tool
    root.addEventListener("dragover", function (e) {
      e.preventDefault();
      root.classList.add("drag");
    });
    root.addEventListener("dragleave", function () { root.classList.remove("drag"); });
    root.addEventListener("drop", function (e) {
      e.preventDefault();
      root.classList.remove("drag");
      var files = e.dataTransfer && e.dataTransfer.files;
      if (!files) return;
      for (var i = 0; i < files.length; i++) {
        var f = files[i];
        var ext = (f.name.split(".").pop() || "").toLowerCase();
        if (ext === "cube" || ext === "xmp") handleLUTFile(f);
        else if (f.type.indexOf("image/") === 0) handlePhotoFile(f);
      }
    });

    photoInput.addEventListener("change", function () {
      if (photoInput.files[0]) handlePhotoFile(photoInput.files[0]);
      photoInput.value = "";
    });
    lutInput.addEventListener("change", function () {
      if (lutInput.files[0]) handleLUTFile(lutInput.files[0]);
      lutInput.value = "";
    });

    strengthSlider.addEventListener("input", function () {
      strengthVal.textContent = strengthSlider.value + "%";
      renderPreview();
    });
    splitSlider.addEventListener("input", function () {
      splitVal.textContent = splitSlider.value + "%";
      renderPreview();
    });

    function startHold(e) {
      e.preventDefault();
      holdingOriginal = true;
      renderPreview();
    }
    function endHold() {
      if (!holdingOriginal) return;
      holdingOriginal = false;
      renderPreview();
    }
    if (holdBtn) {
      holdBtn.addEventListener("pointerdown", startHold);
      window.addEventListener("pointerup", endHold);
      window.addEventListener("pointercancel", endHold);
    }
    canvas.addEventListener("pointerdown", startHold);

    if (resetBtn) {
      resetBtn.addEventListener("click", loadSamplePhoto);
    }

    downloadBtn.addEventListener("click", function () {
      if (!fullImage) return;
      var maxExport = 3840;
      var scale = Math.min(1, maxExport / Math.max(fullImage.naturalWidth, fullImage.naturalHeight));
      var ew = Math.max(1, Math.round(fullImage.naturalWidth * scale));
      var eh = Math.max(1, Math.round(fullImage.naturalHeight * scale));
      var off = document.createElement("canvas");
      off.width = ew;
      off.height = eh;
      var octx = off.getContext("2d");
      octx.drawImage(fullImage, 0, 0, ew, eh);
      var src = octx.getImageData(0, 0, ew, eh);
      var dst = octx.createImageData(ew, eh);
      E.applyCubeToImageData(src, dst, currentCube, Number(strengthSlider.value) / 100, 0);
      octx.putImageData(dst, 0, 0);
      off.toBlob(function (blob) {
        if (!blob) return;
        var url = URL.createObjectURL(blob);
        var a = document.createElement("a");
        a.href = url;
        a.download = "lut-camera-" + E.sanitizeTitle(currentName).toLowerCase().replace(/[^a-z0-9]+/g, "-") + ".jpg";
        document.body.appendChild(a);
        a.click();
        a.remove();
        setTimeout(function () { URL.revokeObjectURL(url); }, 1000);
        if (upsellBanner) upsellBanner.hidden = false;
      }, "image/jpeg", 0.94);
    });

    renderPresetChips();
    loadSamplePhoto();
  });
})();
