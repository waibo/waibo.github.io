/**
 * Tool 3: .cube 65³ -> 33³ LUT Resampler, Validator & Cleaner
 * Resamples large 65-point .cube LUTs to mobile-ready 33³ / 17³, cleans dirty TITLE headers,
 * normalizes DOMAIN_MIN/MAX, expands 1D LUTs to 3D, and computes color accuracy delta.
 */
(function () {
  "use strict";

  document.addEventListener("DOMContentLoaded", function () {
    var root = document.getElementById("lut-resizer-tool");
    if (!root || !window.LUTEngine) return;

    var E = window.LUTEngine;
    var i18n = {};
    try {
      i18n = JSON.parse(document.getElementById("lut-tool-i18n").textContent || "{}");
    } catch (e) {}

    var fileInput = document.getElementById("rs-file-input");
    var dropzone = document.getElementById("rs-dropzone");
    var sampleBtn = document.getElementById("rs-sample-btn");
    var workspace = document.getElementById("rs-workspace");
    var statusEl = document.getElementById("rs-status");
    var errBanner = document.getElementById("rs-error");
    var canvas = document.getElementById("rs-canvas");
    var ctx = canvas.getContext("2d", { willReadFrequently: true });
    var sizeSelect = document.getElementById("rs-target-size");
    var titleInput = document.getElementById("rs-title-input");
    var metaGrid = document.getElementById("rs-meta");
    var warningsEl = document.getElementById("rs-warnings");
    var downloadBtn = document.getElementById("rs-download");
    var anotherBtn = document.getElementById("rs-another");
    var splitSlider = document.getElementById("rs-split");
    var upsellBanner = document.getElementById("rs-result-cta");

    var sourceCube = null;
    var sourceBytes = 0;
    var sourceName = "lut";
    var outputCube = null;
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
      if (!outputCube || !sampleSrc) return;
      var splitRatio = Number(splitSlider.value) / 100;
      E.applyCubeToImageData(sampleSrc, sampleDst, outputCube, 1, splitRatio);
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

    function recomputeOutput() {
      if (!sourceCube) return;
      var targetSize = parseInt(sizeSelect.value, 10) || 33;
      outputCube = E.resampleCube(sourceCube, targetSize, sourceCube.domainMin, sourceCube.domainMax);
      var err = E.computeResampleError(sourceCube, outputCube);
      var estOutBytes = targetSize * targetSize * targetSize * 28 + 90;
      var pctDiff = sourceBytes > 0 ? Math.round(((estOutBytes - sourceBytes) / sourceBytes) * 100) : 0;
      var savingsText = pctDiff < 0 ? " (" + pctDiff + "%)" : "";
      var srcLabel = sourceCube.lutType === "1D" ? (sourceCube.sourceSize1D + " (1D → 3D)") : (sourceCube.size + "³");

      metaGrid.innerHTML =
        '<div class="lut-stat"><span>' + (i18n.statInput || "Input Grid") + '</span><strong>' + srcLabel + '</strong></div>' +
        '<div class="lut-stat"><span>' + (i18n.statInputSize || "Input File Size") + '</span><strong>' + E.formatBytes(sourceBytes) + '</strong></div>' +
        '<div class="lut-stat"><span>' + (i18n.statOutputSize || "Output Size") + '</span><strong>' + targetSize + '³ · ~' + E.formatBytes(estOutBytes) + savingsText + '</strong></div>' +
        '<div class="lut-stat"><span>' + (i18n.statDelta || "Max Color Delta") + '</span><strong>Δ ' + err.maxDelta.toFixed(4) + '</strong></div>';

      if (sourceCube.warnings && sourceCube.warnings.length > 0) {
        warningsEl.hidden = false;
        warningsEl.textContent = (i18n.cleanedNotice || "Auto-fixed: ") + sourceCube.warnings.join(", ");
      } else {
        warningsEl.hidden = true;
      }

      ensureSamplePhoto(renderPreview);
    }

    function processCubeText(text, filename, byteLength) {
      errBanner.hidden = true;
      try {
        var parsed = E.parseCube(text, filename);
        sourceCube = parsed;
        sourceBytes = byteLength || text.length;
        sourceName = (filename || parsed.title || "lut").replace(/\.[^.]+$/, "");
        titleInput.value = parsed.title;
        // Smart default: if input is >33³, default to 33³; if 33³, default to 17³ or 33³
        sizeSelect.value = parsed.size > 33 ? "33" : "33";
        dropzone.hidden = true;
        workspace.hidden = false;
        statusEl.textContent = (i18n.cubeOk || "Valid .cube LUT ({rows} data rows) — ready to resample & clean").replace("{rows}", parsed.rowCount.toLocaleString());
        statusEl.className = "pb-exif-banner ok";
        recomputeOutput();
        if (upsellBanner) upsellBanner.hidden = false;
      } catch (err) {
        errBanner.hidden = false;
        if (err && err.code === "ROW_MISMATCH") {
          errBanner.textContent = (i18n.rowMismatch || "Corrupted .cube file: expected {expected} RGB rows, found {found}.").replace("{expected}", err.expected).replace("{found}", err.found);
        } else {
          errBanner.textContent = (i18n.parseErr || "Could not parse .cube file: ") + (err && (err.detail || err.code) || "invalid format");
        }
      }
    }

    async function handleFile(file) {
      if (!file) return;
      var buf = await file.arrayBuffer();
      var text = E.decodeFileBuffer(buf);
      processCubeText(text, file.name, file.size);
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

    sampleBtn.addEventListener("click", function () {
      // Generate a real 65³ cube in-memory (~7.7 MB equivalent) from Teal & Orange recipe
      var cube65 = E.bakeRecipe("tealOrange", 65);
      sourceCube = {
        format: "cube",
        lutType: "3D",
        size: 65,
        data: cube65.data,
        title: "Teal & Orange 65pt Demo",
        domainMin: [0, 0, 0],
        domainMax: [1, 1, 1],
        rowCount: 65 * 65 * 65,
        expectedRows: 65 * 65 * 65,
        outOfRangeCount: 0,
        warnings: ["TITLE_CLEANED"]
      };
      sourceBytes = 65 * 65 * 65 * 28 + 90;
      sourceName = "Teal-Orange-65pt";
      titleInput.value = sourceCube.title;
      sizeSelect.value = "33";
      dropzone.hidden = true;
      workspace.hidden = false;
      errBanner.hidden = true;
      statusEl.textContent = (i18n.cubeOk || "Valid .cube LUT ({rows} data rows) — ready to resample & clean").replace("{rows}", (65 * 65 * 65).toLocaleString());
      statusEl.className = "pb-exif-banner ok";
      recomputeOutput();
      if (upsellBanner) upsellBanner.hidden = false;
    });

    sizeSelect.addEventListener("change", recomputeOutput);
    splitSlider.addEventListener("input", renderPreview);

    anotherBtn.addEventListener("click", function () {
      workspace.hidden = true;
      dropzone.hidden = false;
      errBanner.hidden = true;
    });

    downloadBtn.addEventListener("click", function () {
      if (!outputCube) return;
      var text = E.serializeCube(outputCube, titleInput.value || sourceCube.title);
      var fname = E.sanitizeTitle(sourceName).replace(/\s+/g, "-") + "_" + outputCube.size + "pt.cube";
      E.downloadText(fname, text);
    });
  });
})();
