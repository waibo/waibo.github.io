/**
 * Tool 2: Adobe .xmp Enhanced Profile to .cube 3D LUT Converter
 * Ports LUTFile.swift's exact ACR ASCII85 + zlib + 16-bit delta RGBTable decoder.
 */
(function () {
  "use strict";

  document.addEventListener("DOMContentLoaded", function () {
    var root = document.getElementById("lut-xmp-tool");
    if (!root || !window.LUTEngine) return;

    var E = window.LUTEngine;
    var i18n = {};
    try {
      i18n = JSON.parse(document.getElementById("lut-tool-i18n").textContent || "{}");
    } catch (e) {}

    var fileInput = document.getElementById("xmp-file-input");
    var dropzone = document.getElementById("xmp-dropzone");
    var sampleBtn = document.getElementById("xmp-sample-btn");
    var workspace = document.getElementById("xmp-workspace");
    var statusEl = document.getElementById("xmp-status");
    var errBanner = document.getElementById("xmp-error");
    var canvas = document.getElementById("xmp-canvas");
    var ctx = canvas.getContext("2d", { willReadFrequently: true });
    var sizeSelect = document.getElementById("xmp-target-size");
    var titleInput = document.getElementById("xmp-title-input");
    var metaGrid = document.getElementById("xmp-meta");
    var downloadBtn = document.getElementById("xmp-download");
    var anotherBtn = document.getElementById("xmp-another");
    var splitSlider = document.getElementById("xmp-split");
    var upsellBanner = document.getElementById("xmp-result-cta");

    var parsedCube = null;
    var sourceName = "profile";
    var sampleSrc = null;
    var sampleDst = null;

    function ensureSamplePhoto(cb) {
      if (sampleSrc) { cb(); return; }
      var img = new Image();
      img.crossOrigin = "anonymous";
      img.onload = function () {
        var maxDim = 640;
        var scale = Math.min(1, maxDim / Math.max(img.naturalWidth, img.naturalHeight));
        canvas.width = Math.max(1, Math.round(img.naturalWidth * scale));
        canvas.height = Math.max(1, Math.round(img.naturalHeight * scale));
        ctx.drawImage(img, 0, 0, canvas.width, canvas.height);
        sampleSrc = ctx.getImageData(0, 0, canvas.width, canvas.height);
        sampleDst = ctx.createImageData(canvas.width, canvas.height);
        cb();
      };
      img.src = root.getAttribute("data-sample");
    }

    function renderPreview() {
      if (!parsedCube || !sampleSrc) return;
      var splitRatio = Number(splitSlider.value) / 100;
      E.applyCubeToImageData(sampleSrc, sampleDst, parsedCube, 1, splitRatio);
      ctx.putImageData(sampleDst, 0, 0);
      if (splitRatio > 0.01 && splitRatio < 0.99) {
        var sx = Math.round(canvas.width * splitRatio);
        ctx.strokeStyle = "rgba(255,255,255,0.9)";
        ctx.lineWidth = 2;
        ctx.beginPath();
        ctx.moveTo(sx, 0);
        ctx.lineTo(sx, canvas.height);
        ctx.stroke();
      }
    }

    function updateMeta() {
      if (!parsedCube) return;
      var targetVal = sizeSelect.value === "orig" ? parsedCube.size : parseInt(sizeSelect.value, 10);
      var approxBytes = targetVal * targetVal * targetVal * 28 + 80;
      metaGrid.innerHTML =
        '<div class="lut-stat"><span>' + (i18n.statSourceGrid || "Source 3D Grid") + '</span><strong>' + parsedCube.size + '³ (' + (parsedCube.size * parsedCube.size * parsedCube.size).toLocaleString() + ')</strong></div>' +
        '<div class="lut-stat"><span>' + (i18n.statGamma || "Embedded Gamma") + '</span><strong>' + (parsedCube.isLinearGamma ? "Linear → sRGB" : "sRGB") + '</strong></div>' +
        '<div class="lut-stat"><span>' + (i18n.statOutputGrid || "Output .cube Grid") + '</span><strong>' + targetVal + '³</strong></div>' +
        '<div class="lut-stat"><span>' + (i18n.statEstSize || "Estimated .cube Size") + '</span><strong>~' + E.formatBytes(approxBytes) + '</strong></div>';
    }

    async function processXMPText(text, filename) {
      errBanner.hidden = true;
      try {
        var cube = await E.parseXMP(text, filename);
        parsedCube = cube;
        sourceName = (filename || cube.title || "profile").replace(/\.[^.]+$/, "");
        titleInput.value = cube.title;
        dropzone.hidden = true;
        workspace.hidden = false;
        statusEl.textContent = (i18n.xmpOk || "Decoded Adobe RGBTable ({size}³) locally — ready to export as .cube").replace("{size}", cube.size);
        statusEl.className = "pb-exif-banner ok";
        updateMeta();
        ensureSamplePhoto(renderPreview);
        if (upsellBanner) upsellBanner.hidden = false;
      } catch (err) {
        errBanner.hidden = false;
        if (err && err.code === "XMP_NO_RGBTABLE") {
          var msg = err.isSliderPreset
            ? (i18n.xmpSliderErr || "This .xmp file is a Lightroom Develop Slider Preset ({n} slider settings) and does not contain an embedded 3D RGBTable LUT. Only Adobe Enhanced Profiles (.xmp with crs:RGBTable) can be converted losslessly into a 3D .cube LUT.").replace("{n}", err.sliderCount)
            : (i18n.xmpNoLutErr || "No crs:RGBTable 3D LUT found in this .xmp file.");
          errBanner.textContent = msg;
        } else {
          errBanner.textContent = (i18n.parseErr || "Could not decode .xmp file: ") + (err && (err.detail || err.code) || "invalid XML");
        }
      }
    }

    async function handleFile(file) {
      if (!file) return;
      var buf = await file.arrayBuffer();
      var text = E.decodeFileBuffer(buf);
      await processXMPText(text, file.name);
    }

    dropzone.addEventListener("dragover", function (e) { e.preventDefault(); dropzone.classList.add("drag"); });
    dropzone.addEventListener("dragleave", function () { dropzone.classList.remove("drag"); });
    dropzone.addEventListener("drop", function (e) {
      e.preventDefault();
      dropzone.classList.remove("drag");
      if (e.dataTransfer && e.dataTransfer.files[0]) handleFile(e.dataTransfer.files[0]);
    });

    fileInput.addEventListener("change", function () {
      if (fileInput.files[0]) handleFile(fileInput.files[0]);
      fileInput.value = "";
    });

    sampleBtn.addEventListener("click", async function () {
      var sampleXmp = await E.generateSampleXMP("portrait");
      await processXMPText(sampleXmp, "Portrait-Film-Profile.xmp");
    });

    sizeSelect.addEventListener("change", updateMeta);
    splitSlider.addEventListener("input", renderPreview);

    anotherBtn.addEventListener("click", function () {
      workspace.hidden = true;
      dropzone.hidden = false;
      errBanner.hidden = true;
    });

    downloadBtn.addEventListener("click", function () {
      if (!parsedCube) return;
      var targetSize = sizeSelect.value === "orig" ? parsedCube.size : parseInt(sizeSelect.value, 10);
      var outCube = E.resampleCube(parsedCube, targetSize);
      var cubeText = E.serializeCube(outCube, titleInput.value || parsedCube.title);
      var fname = E.sanitizeTitle(sourceName).replace(/\s+/g, "-") + "_" + targetSize + "pt.cube";
      E.downloadText(fname, cubeText);
    });
  });
})();
