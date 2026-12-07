/**
 * LUTEngine — 100% browser-local 3D LUT engine for LUT Camera (nicerhythm.net/LUTCamera/).
 * Direct 1:1 port of LUTFile.swift, FilterCube.swift, and PhotoFilter.swift.
 * Zero server uploads, zero external dependencies.
 */
(function (global) {
  "use strict";

  function clamp01(v) {
    return v < 0 ? 0 : v > 1 ? 1 : v;
  }

  function linearToSRGB(c) {
    var x = clamp01(c);
    return x <= 0.0031308 ? 12.92 * x : 1.055 * Math.pow(x, 1 / 2.4) - 0.055;
  }

  function domainFraction(x, lo, hi) {
    if (!(hi > lo)) return clamp01(x);
    if (x <= lo) return 0;
    if (x >= hi) return 1;
    return clamp01((x - lo) / (hi - lo));
  }

  // ---------- 14 Built-in Film Recipes (exact port of PhotoFilter.swift & FilterCube.swift) ----------

  var DEFAULT_RECIPE = {
    temperature: 0, tint: 0, brightness: 0, contrast: 0,
    fade: 0, rolloff: 0, saturation: 0, vibrance: 0,
    greenSaturation: 0, greenShift: 0, blueShift: 0, tealOrange: 0,
    crush: 0, monochrome: 0, monoWeights: [0.2126, 0.7152, 0.0722],
    toe: 0, shoulder: 0,
    shadowTone: [0.5, 0.5, 0.5], shadowAmount: 0,
    highlightTone: [0.5, 0.5, 0.5], highlightAmount: 0
  };

  function makeRecipe(overrides) {
    var r = {};
    for (var k in DEFAULT_RECIPE) r[k] = DEFAULT_RECIPE[k];
    for (var o in overrides) r[o] = overrides[o];
    return r;
  }

  var BUILTIN_FILTERS = [
    { key: "tealOrange", name: "Teal & Orange", recipe: makeRecipe({ contrast: 0.25, saturation: 0.06, tealOrange: 1, shadowTone: [0.1, 0.45, 0.55], shadowAmount: 0.12, highlightTone: [1, 0.75, 0.5], highlightAmount: 0.08 }) },
    { key: "portrait", name: "Portrait Film", recipe: makeRecipe({ temperature: 0.2, tint: 0.04, contrast: 0.05, fade: 0.02, rolloff: 0.03, saturation: -0.03, vibrance: 0.1, greenSaturation: -0.35, greenShift: 0.08, toe: 0.3, shoulder: 0.45, shadowTone: [0.35, 0.45, 0.5], shadowAmount: 0.05, highlightTone: [1, 0.9, 0.75], highlightAmount: 0.07 }) },
    { key: "airy", name: "Airy", recipe: makeRecipe({ temperature: -0.15, brightness: 0.24, contrast: -0.14, fade: 0.015, saturation: -0.05, greenShift: 0.16, shoulder: 0.3, shadowTone: [0.4, 0.6, 0.65], shadowAmount: 0.07 }) },
    { key: "vivid", name: "Vivid Slide", recipe: makeRecipe({ temperature: 0.05, contrast: 0.35, saturation: 0.3, vibrance: 0.2, blueShift: -0.04, crush: 0.03, toe: 0.3, shoulder: 0.25 }) },
    { key: "warm", name: "Sunlit", recipe: makeRecipe({ temperature: 0.45, tint: 0.05, contrast: 0.08, fade: 0.02, vibrance: 0.15, highlightTone: [1, 0.85, 0.6], highlightAmount: 0.06 }) },
    { key: "cool", name: "Crisp", recipe: makeRecipe({ temperature: -0.4, contrast: 0.15, saturation: -0.05, vibrance: 0.1, shadowTone: [0.2, 0.4, 0.6], shadowAmount: 0.08 }) },
    { key: "soft", name: "Soft", recipe: makeRecipe({ temperature: 0.12, brightness: 0.08, contrast: -0.22, fade: 0.02, rolloff: 0.02, saturation: -0.08, shoulder: 0.6, highlightTone: [1, 0.92, 0.82], highlightAmount: 0.05 }) },
    { key: "faded", name: "Faded", recipe: makeRecipe({ temperature: 0.18, tint: 0.1, contrast: -0.08, fade: 0.09, rolloff: 0.05, saturation: -0.22, toe: 0.3, shoulder: 0.4, shadowTone: [0.45, 0.35, 0.5], shadowAmount: 0.14, highlightTone: [1, 0.92, 0.75], highlightAmount: 0.14 }) },
    { key: "golden", name: "Golden Hour", recipe: makeRecipe({ temperature: 0.5, tint: -0.02, contrast: 0.1, fade: 0.03, vibrance: 0.2, shoulder: 0.3, shadowTone: [0.5, 0.35, 0.3], shadowAmount: 0.05, highlightTone: [1, 0.88, 0.35], highlightAmount: 0.12 }) },
    { key: "documentary", name: "Documentary", recipe: makeRecipe({ temperature: -0.06, contrast: 0.43, fade: 0.02, saturation: -0.37, greenSaturation: -0.3, greenShift: -0.18, toe: 0.5, shadowTone: [0.25, 0.4, 0.45], shadowAmount: 0.1, highlightTone: [1, 0.9, 0.7], highlightAmount: 0.06 }) },
    { key: "moody", name: "Moody", recipe: makeRecipe({ temperature: -0.18, brightness: -0.15, contrast: 0.25, fade: 0.06, rolloff: 0.1, saturation: -0.36, greenSaturation: -0.36, greenShift: 0.18, toe: 0.4, shadowTone: [0.15, 0.3, 0.4], shadowAmount: 0.15 }) },
    { key: "monoClassic", name: "Black & White", recipe: makeRecipe({ contrast: 0.12, monochrome: 1, monoWeights: [0.32, 0.56, 0.12], toe: 0.3, shoulder: 0.3 }) },
    { key: "monoContrast", name: "High Contrast B&W", recipe: makeRecipe({ contrast: 0.5, crush: 0.02, monochrome: 1, monoWeights: [0.5, 0.4, 0.1], toe: 0.5, shoulder: 0.2 }) },
    { key: "monoWarm", name: "Warm Mono", recipe: makeRecipe({ contrast: 0.05, fade: 0.04, monochrome: 1, monoWeights: [0.3, 0.59, 0.11], shoulder: 0.4, shadowTone: [0.58, 0.47, 0.36], shadowAmount: 0.2, highlightTone: [1, 0.93, 0.78], highlightAmount: 0.18 }) }
  ];

  function hueDelta(a, b) {
    var d = (b - a) % 360;
    if (d > 180) d -= 360;
    if (d < -180) d += 360;
    return d;
  }

  function bump(hue, center, width) {
    var d = Math.abs(hueDelta(center, hue));
    if (d >= width) return 0;
    return 0.5 + 0.5 * Math.cos((d / width) * Math.PI);
  }

  function rgbToHsv(r, g, b) {
    var maxV = Math.max(r, g, b);
    var minV = Math.min(r, g, b);
    var delta = maxV - minV;
    var h = 0;
    if (delta > 0) {
      if (maxV === r) h = 60 * ((g - b) / delta);
      else if (maxV === g) h = 60 * ((b - r) / delta + 2);
      else h = 60 * ((r - g) / delta + 4);
    }
    if (h < 0) h += 360;
    return [h, maxV > 0 ? delta / maxV : 0, maxV];
  }

  function hsvToRgb(h, s, v) {
    h = h % 360;
    if (h < 0) h += 360;
    var c = v * s;
    var x = c * (1 - Math.abs(((h / 60) % 2) - 1));
    var m = v - c;
    var r, g, b;
    if (h < 60) { r = c; g = x; b = 0; }
    else if (h < 120) { r = x; g = c; b = 0; }
    else if (h < 180) { r = 0; g = c; b = x; }
    else if (h < 240) { r = 0; g = x; b = c; }
    else if (h < 300) { r = x; g = 0; b = c; }
    else { r = c; g = 0; b = x; }
    return [r + m, g + m, b + m];
  }

  function toneCurve(x, p) {
    var y = x;
    if (p.brightness !== 0) {
      y = Math.pow(y, Math.pow(2, -p.brightness * 2));
    }
    if (p.contrast > 0) {
      var s = y < 0.5 ? 2 * y * y : 1 - 2 * (1 - y) * (1 - y);
      y += p.contrast * (s - y);
    } else if (p.contrast < 0) {
      y += p.contrast * 0.5 * (y - 0.5);
    }
    if (p.crush > 0) {
      y = Math.max(0, (y - p.crush) / (1 - p.crush));
    }
    var reach = 0.35;
    if (p.toe > 0 && y < reach) {
      y -= (p.toe * 0.8 * y * (reach - y) * (reach - y)) / (reach * reach);
    }
    if (p.shoulder > 0 && y > 1 - reach) {
      var d = y - (1 - reach);
      y += (p.shoulder * 0.8 * (1 - y) * d * d) / (reach * reach);
    }
    y = p.fade + y * (1 - p.fade - p.rolloff);
    return clamp01(y);
  }

  function transformRGB(r, g, b, p) {
    r = clamp01(r * (1 + 0.08 * p.temperature));
    b = clamp01(b * (1 - 0.1 * p.temperature));
    g = clamp01(g * (1 - 0.05 * p.tint));

    if (p.greenSaturation !== 0 || p.greenShift !== 0 || p.blueShift !== 0 || p.tealOrange !== 0) {
      var hsv = rgbToHsv(r, g, b);
      var h = hsv[0], s = hsv[1], v = hsv[2];
      if (s > 0.0001) {
        var green = bump(h, 120, 55);
        s *= 1 + p.greenSaturation * green;
        h += p.greenShift * 40 * green;
        h += p.blueShift * 40 * bump(h, 225, 40);
        if (p.tealOrange > 0) {
          var warm = bump(h, 30, 45);
          var cold = bump(h, 190, 80);
          h += p.tealOrange * (warm * hueDelta(h, 30) * 0.5 + cold * hueDelta(h, 190) * 0.45);
          s *= 1 + p.tealOrange * 0.2 * Math.max(warm, cold);
        }
        var res = hsvToRgb(h, clamp01(s), v);
        r = res[0]; g = res[1]; b = res[2];
      }
    }

    var y = 0.2126 * r + 0.7152 * g + 0.0722 * b;
    var chroma = Math.max(r, g, b) - Math.min(r, g, b);
    var sat = 1 + p.saturation + p.vibrance * (1 - Math.min(1, chroma * 1.6));
    r = clamp01(y + (r - y) * sat);
    g = clamp01(y + (g - y) * sat);
    b = clamp01(y + (b - y) * sat);

    if (p.monochrome > 0) {
      var gray = p.monoWeights[0] * r + p.monoWeights[1] * g + p.monoWeights[2] * b;
      r = r + (gray - r) * p.monochrome;
      g = g + (gray - g) * p.monochrome;
      b = b + (gray - b) * p.monochrome;
    }

    r = toneCurve(r, p);
    g = toneCurve(g, p);
    b = toneCurve(b, p);

    var l = 0.2126 * r + 0.7152 * g + 0.0722 * b;
    var sw = p.shadowAmount * (1 - l) * (1 - l);
    var hw = p.highlightAmount * l * l;
    r = clamp01(r + sw * (p.shadowTone[0] - 0.5) + hw * (p.highlightTone[0] - 0.5));
    g = clamp01(g + sw * (p.shadowTone[1] - 0.5) + hw * (p.highlightTone[1] - 0.5));
    b = clamp01(b + sw * (p.shadowTone[2] - 0.5) + hw * (p.highlightTone[2] - 0.5));
    return [r, g, b];
  }

  var bakedCache = {};

  function bakeRecipe(key, size) {
    size = size || 33;
    var cacheKey = key + "_" + size;
    if (bakedCache[cacheKey]) return bakedCache[cacheKey];
    var entry = BUILTIN_FILTERS.find(function (f) { return f.key === key; });
    if (!entry) return null;
    var n = size;
    var step = 1 / (n - 1);
    var data = new Float32Array(n * n * n * 3);
    var p = entry.recipe;
    var idx = 0;
    for (var b = 0; b < n; b++) {
      var fb = b * step;
      for (var g = 0; g < n; g++) {
        var fg = g * step;
        for (var r = 0; r < n; r++) {
          var out = transformRGB(r * step, fg, fb, p);
          data[idx++] = out[0];
          data[idx++] = out[1];
          data[idx++] = out[2];
        }
      }
    }
    var cube = {
      format: "builtin",
      lutType: "3D",
      size: n,
      data: data,
      title: entry.name,
      domainMin: [0, 0, 0],
      domainMax: [1, 1, 1]
    };
    bakedCache[cacheKey] = cube;
    return cube;
  }

  // ---------- Trilinear Sampling & Resampling ----------

  function sampleCubeRGB(data, n, pr, pg, pb) {
    var maxIdx = n - 1;
    var x = clamp01(pr) * maxIdx;
    var y = clamp01(pg) * maxIdx;
    var z = clamp01(pb) * maxIdx;
    var x0 = Math.floor(x), y0 = Math.floor(y), z0 = Math.floor(z);
    var x1 = x0 < maxIdx ? x0 + 1 : maxIdx;
    var y1 = y0 < maxIdx ? y0 + 1 : maxIdx;
    var z1 = z0 < maxIdx ? z0 + 1 : maxIdx;
    var fx = x - x0, fy = y - y0, fz = z - z0;
    var wx0 = 1 - fx, wy0 = 1 - fy, wz0 = 1 - fz;

    var strideZ = n * n;
    var i000 = (z0 * strideZ + y0 * n + x0) * 3;
    var i100 = (z0 * strideZ + y0 * n + x1) * 3;
    var i010 = (z0 * strideZ + y1 * n + x0) * 3;
    var i110 = (z0 * strideZ + y1 * n + x1) * 3;
    var i001 = (z1 * strideZ + y0 * n + x0) * 3;
    var i101 = (z1 * strideZ + y0 * n + x1) * 3;
    var i011 = (z1 * strideZ + y1 * n + x0) * 3;
    var i111 = (z1 * strideZ + y1 * n + x1) * 3;

    var w000 = wx0 * wy0 * wz0, w100 = fx * wy0 * wz0;
    var w010 = wx0 * fy * wz0,  w110 = fx * fy * wz0;
    var w001 = wx0 * wy0 * fz,  w101 = fx * wy0 * fz;
    var w011 = wx0 * fy * fz,   w111 = fx * fy * fz;

    var r = data[i000] * w000 + data[i100] * w100 + data[i010] * w010 + data[i110] * w110 +
            data[i001] * w001 + data[i101] * w101 + data[i011] * w011 + data[i111] * w111;
    var g = data[i000 + 1] * w000 + data[i100 + 1] * w100 + data[i010 + 1] * w010 + data[i110 + 1] * w110 +
            data[i001 + 1] * w001 + data[i101 + 1] * w101 + data[i011 + 1] * w011 + data[i111 + 1] * w111;
    var b = data[i000 + 2] * w000 + data[i100 + 2] * w100 + data[i010 + 2] * w010 + data[i110 + 2] * w110 +
            data[i001 + 2] * w001 + data[i101 + 2] * w101 + data[i011 + 2] * w011 + data[i111 + 2] * w111;
    return [r, g, b];
  }

  function resampleCube(cube, targetSize, domainMin, domainMax) {
    var dMin = domainMin || cube.domainMin || [0, 0, 0];
    var dMax = domainMax || cube.domainMax || [1, 1, 1];
    var isDefaultDomain = dMin[0] === 0 && dMin[1] === 0 && dMin[2] === 0 &&
                          dMax[0] === 1 && dMax[1] === 1 && dMax[2] === 1;
    if (cube.size === targetSize && isDefaultDomain) {
      return {
        format: cube.format,
        lutType: "3D",
        size: targetSize,
        data: new Float32Array(cube.data),
        title: cube.title,
        domainMin: [0, 0, 0],
        domainMax: [1, 1, 1]
      };
    }
    var n = targetSize;
    var out = new Float32Array(n * n * n * 3);
    var step = 1 / (n - 1);
    var srcData = cube.data;
    var srcSize = cube.size;
    var idx = 0;
    for (var b = 0; b < n; b++) {
      var pb = domainFraction(b * step, dMin[2], dMax[2]);
      for (var g = 0; g < n; g++) {
        var pg = domainFraction(g * step, dMin[1], dMax[1]);
        for (var r = 0; r < n; r++) {
          var pr = domainFraction(r * step, dMin[0], dMax[0]);
          var rgb = sampleCubeRGB(srcData, srcSize, pr, pg, pb);
          out[idx++] = clamp01(rgb[0]);
          out[idx++] = clamp01(rgb[1]);
          out[idx++] = clamp01(rgb[2]);
        }
      }
    }
    return {
      format: cube.format,
      lutType: "3D",
      size: n,
      data: out,
      title: cube.title,
      domainMin: [0, 0, 0],
      domainMax: [1, 1, 1]
    };
  }

  function computeResampleError(srcCube, dstCube) {
    // Compare 10x10x10 = 1000 evenly distributed points across RGB space
    var steps = 10;
    var maxErr = 0;
    var sumErr = 0;
    var count = 0;
    var dMin = srcCube.domainMin || [0, 0, 0];
    var dMax = srcCube.domainMax || [1, 1, 1];
    for (var b = 0; b < steps; b++) {
      var fb = b / (steps - 1);
      for (var g = 0; g < steps; g++) {
        var fg = g / (steps - 1);
        for (var r = 0; r < steps; r++) {
          var fr = r / (steps - 1);
          var s = sampleCubeRGB(
            srcCube.data, srcCube.size,
            domainFraction(fr, dMin[0], dMax[0]),
            domainFraction(fg, dMin[1], dMax[1]),
            domainFraction(fb, dMin[2], dMax[2])
          );
          var d = sampleCubeRGB(dstCube.data, dstCube.size, fr, fg, fb);
          var e = Math.max(Math.abs(s[0] - d[0]), Math.abs(s[1] - d[1]), Math.abs(s[2] - d[2]));
          if (e > maxErr) maxErr = e;
          sumErr += e;
          count++;
        }
      }
    }
    return { maxDelta: maxErr, avgDelta: sumErr / count };
  }

  // ---------- .cube Parser & Serializer ----------

  function sanitizeTitle(title) {
    if (!title) return "";
    return title.replace(/[\r\n\t]+/g, " ").replace(/["\\]/g, "").replace(/[^\x20-\x7E\u00A0-\uFFFF]/g, "").trim().slice(0, 80);
  }

  function sampleCurve1D(curve, t) {
    var x = clamp01(t) * (curve.length - 1);
    var i0 = Math.floor(x);
    var i1 = i0 + 1 < curve.length ? i0 + 1 : curve.length - 1;
    var f = x - i0;
    return clamp01(curve[i0] * (1 - f) + curve[i1] * f);
  }

  function expand1DTo3D(curves, domainMin, domainMax, targetSize) {
    var n = targetSize || 33;
    var out = new Float32Array(n * n * n * 3);
    var step = 1 / (n - 1);
    var idx = 0;
    for (var b = 0; b < n; b++) {
      var ob = sampleCurve1D(curves[2], domainFraction(b * step, domainMin[2], domainMax[2]));
      for (var g = 0; g < n; g++) {
        var og = sampleCurve1D(curves[1], domainFraction(g * step, domainMin[1], domainMax[1]));
        for (var r = 0; r < n; r++) {
          var or = sampleCurve1D(curves[0], domainFraction(r * step, domainMin[0], domainMax[0]));
          out[idx++] = or;
          out[idx++] = og;
          out[idx++] = ob;
        }
      }
    }
    return out;
  }

  function decodeFileBuffer(arrayBuffer) {
    var bytes = new Uint8Array(arrayBuffer);
    if (bytes.length >= 2) {
      if (bytes[0] === 0xFF && bytes[1] === 0xFE) {
        return new TextDecoder("utf-16le").decode(bytes.subarray(2));
      }
      if (bytes[0] === 0xFE && bytes[1] === 0xFF) {
        return new TextDecoder("utf-16be").decode(bytes.subarray(2));
      }
      if (bytes.length >= 3 && bytes[0] === 0xEF && bytes[1] === 0xBB && bytes[2] === 0xBF) {
        return new TextDecoder("utf-8").decode(bytes.subarray(3));
      }
    }
    return new TextDecoder("utf-8").decode(bytes);
  }

  function parseCube(text, filename) {
    var size3D = 0;
    var size1D = 0;
    var domainMin = [0, 0, 0];
    var domainMax = [1, 1, 1];
    var rawTitle = "";
    var warnings = [];
    var outOfRangeCount = 0;
    var nums = [];

    var lines = text.split(/\r?\n/);
    for (var i = 0; i < lines.length; i++) {
      var line = lines[i];
      var hash = line.indexOf("#");
      if (hash >= 0) line = line.slice(0, hash);
      line = line.trim();
      if (!line) continue;

      // Fast numeric check
      var c0 = line.charCodeAt(0);
      if ((c0 >= 48 && c0 <= 57) || c0 === 45 || c0 === 46 || c0 === 43) {
        var parts = line.split(/\s+/);
        if (parts.length >= 3) {
          var vr = Number(parts[0]), vg = Number(parts[1]), vb = Number(parts[2]);
          if (Number.isFinite(vr) && Number.isFinite(vg) && Number.isFinite(vb)) {
            if (vr < 0 || vr > 1 || vg < 0 || vg > 1 || vb < 0 || vb > 1) outOfRangeCount++;
            nums.push(clamp01(vr), clamp01(vg), clamp01(vb));
            continue;
          }
        }
      }

      var fields = line.split(/\s+/);
      var head = fields[0].toUpperCase();
      if (head === "TITLE") {
        var rest = line.slice(fields[0].length).trim();
        var cleaned = sanitizeTitle(rest);
        if (rest !== '"' + cleaned + '"' && rest !== cleaned) {
          warnings.push("TITLE_CLEANED");
        }
        rawTitle = cleaned;
      } else if (head === "LUT_3D_SIZE") {
        size3D = parseInt(fields[1], 10);
        if (!Number.isFinite(size3D) || size3D < 2 || size3D > 128) {
          throw { code: "MALFORMED", detail: "Invalid LUT_3D_SIZE: " + fields[1] };
        }
      } else if (head === "LUT_1D_SIZE") {
        size1D = parseInt(fields[1], 10);
        if (!Number.isFinite(size1D) || size1D < 2 || size1D > 4096) {
          throw { code: "MALFORMED", detail: "Invalid LUT_1D_SIZE: " + fields[1] };
        }
      } else if (head === "DOMAIN_MIN" && fields.length >= 4) {
        domainMin = [Number(fields[1]), Number(fields[2]), Number(fields[3])];
      } else if (head === "DOMAIN_MAX" && fields.length >= 4) {
        domainMax = [Number(fields[1]), Number(fields[2]), Number(fields[3])];
      } else if ((head === "LUT_3D_INPUT_RANGE" || head === "LUT_1D_INPUT_RANGE") && fields.length >= 3) {
        var lo = Number(fields[1]), hi = Number(fields[2]);
        if (Number.isFinite(lo) && Number.isFinite(hi) && hi > lo) {
          domainMin = [lo, lo, lo];
          domainMax = [hi, hi, hi];
        }
      } else {
        warnings.push("SKIPPED_HEADER:" + fields[0].slice(0, 20));
      }
    }

    var baseName = (filename || "").replace(/\.[^.]+$/, "");
    var finalTitle = rawTitle || sanitizeTitle(baseName) || "Custom LUT";
    if (outOfRangeCount > 0) warnings.push("CLAMPED_VALUES:" + outOfRangeCount);

    var nonStdDomain = domainMin[0] !== 0 || domainMin[1] !== 0 || domainMin[2] !== 0 ||
                       domainMax[0] !== 1 || domainMax[1] !== 1 || domainMax[2] !== 1;
    if (nonStdDomain) warnings.push("NON_STANDARD_DOMAIN");

    if (size3D > 0) {
      var expected3D = size3D * size3D * size3D;
      var foundRows = nums.length / 3;
      if (foundRows !== expected3D) {
        throw { code: "ROW_MISMATCH", expected: expected3D, found: foundRows };
      }
      return {
        format: "cube",
        lutType: "3D",
        size: size3D,
        data: new Float32Array(nums),
        title: finalTitle,
        domainMin: domainMin,
        domainMax: domainMax,
        rowCount: foundRows,
        expectedRows: expected3D,
        outOfRangeCount: outOfRangeCount,
        warnings: warnings
      };
    }

    if (size1D > 0) {
      var found1D = nums.length / 3;
      if (found1D !== size1D) {
        throw { code: "ROW_MISMATCH", expected: size1D, found: found1D };
      }
      var curves = [[], [], []];
      for (var k = 0; k < size1D; k++) {
        curves[0].push(nums[k * 3]);
        curves[1].push(nums[k * 3 + 1]);
        curves[2].push(nums[k * 3 + 2]);
      }
      warnings.push("EXPANDED_1D_TO_3D");
      return {
        format: "cube",
        lutType: "1D",
        sourceSize1D: size1D,
        size: 33,
        data: expand1DTo3D(curves, domainMin, domainMax, 33),
        title: finalTitle,
        domainMin: [0, 0, 0],
        domainMax: [1, 1, 1],
        rowCount: found1D,
        expectedRows: size1D,
        outOfRangeCount: outOfRangeCount,
        warnings: warnings
      };
    }

    throw { code: "NO_SIZE_HEADER" };
  }

  function serializeCube(cube, customTitle) {
    var n = cube.size;
    var count = n * n * n;
    var data = cube.data;
    var safeTitle = sanitizeTitle(customTitle || cube.title || "LUT Camera Export");
    var lines = new Array(count + 4);
    lines[0] = 'TITLE "' + safeTitle + '"';
    lines[1] = "DOMAIN_MIN 0.0 0.0 0.0";
    lines[2] = "DOMAIN_MAX 1.0 1.0 1.0";
    lines[3] = "LUT_3D_SIZE " + n;
    for (var i = 0; i < count; i++) {
      var base = i * 3;
      lines[i + 4] = data[base].toFixed(6) + " " + data[base + 1].toFixed(6) + " " + data[base + 2].toFixed(6);
    }
    return lines.join("\n") + "\n";
  }

  // ---------- Adobe .xmp Enhanced Profile Parser (exact port of LUTFile.swift) ----------

  var ACR_ALPHABET = "0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ.-:+=^!/*?`'|()[]{}@%$#";
  var ACR_MAP = new Int8Array(128).fill(-1);
  for (var ai = 0; ai < ACR_ALPHABET.length; ai++) {
    ACR_MAP[ACR_ALPHABET.charCodeAt(ai)] = ai;
  }

  function decodeACRAscii85(text) {
    var out = [];
    var value = 0;
    var mult = 1;
    var count = 0;
    for (var i = 0; i < text.length; i++) {
      var ch = text.charCodeAt(i);
      if (ch === 32 || ch === 9 || ch === 10 || ch === 13) continue;
      if (ch >= 128) return null;
      var digit = ACR_MAP[ch];
      if (digit < 0) return null;
      value += digit * mult;
      mult *= 85;
      count++;
      if (count === 5) {
        if (value > 0xFFFFFFFF) return null;
        out.push(value & 0xFF, (value >>> 8) & 0xFF, (value >>> 16) & 0xFF, (value >>> 24) & 0xFF);
        value = 0;
        mult = 1;
        count = 0;
      }
    }
    if (count === 1) return null;
    if (count > 1) {
      if (value > 0xFFFFFFFF) return null;
      for (var k = 0; k < count - 1; k++) {
        out.push((value >>> (k * 8)) & 0xFF);
      }
    }
    return new Uint8Array(out);
  }

  function encodeACRAscii85(bytes) {
    var chars = [];
    var i = 0;
    while (i + 4 <= bytes.length) {
      var v = (bytes[i] | (bytes[i + 1] << 8) | (bytes[i + 2] << 16) | (bytes[i + 3] << 24)) >>> 0;
      for (var k = 0; k < 5; k++) {
        chars.push(ACR_ALPHABET[v % 85]);
        v = Math.floor(v / 85);
      }
      i += 4;
    }
    var rem = bytes.length - i;
    if (rem > 0) {
      var rv = 0;
      for (var r = 0; r < rem; r++) rv += bytes[i + r] * Math.pow(256, r);
      for (var m = 0; m < rem + 1; m++) {
        chars.push(ACR_ALPHABET[rv % 85]);
        rv = Math.floor(rv / 85);
      }
    }
    return chars.join("");
  }

  async function zlibInflate(compressedBytes) {
    if (typeof DecompressionStream === "undefined") {
      throw { code: "NO_DECOMPRESSION_STREAM" };
    }
    var stream = new Blob([compressedBytes]).stream().pipeThrough(new DecompressionStream("deflate"));
    var buf = await new Response(stream).arrayBuffer();
    return new Uint8Array(buf);
  }

  async function zlibDeflate(rawBytes) {
    var stream = new Blob([rawBytes]).stream().pipeThrough(new CompressionStream("deflate"));
    var buf = await new Response(stream).arrayBuffer();
    return new Uint8Array(buf);
  }

  function readUInt32LE(bytes, offset) {
    return (bytes[offset] | (bytes[offset + 1] << 8) | (bytes[offset + 2] << 16) | (bytes[offset + 3] << 24)) >>> 0;
  }

  async function parseXMP(text, filename) {
    var parser = new DOMParser();
    var doc = parser.parseFromString(text, "application/xml");
    if (doc.querySelector("parsererror")) {
      throw { code: "INVALID_XML" };
    }

    var rgbTableID = null;
    var tables = {};
    var sliderAttrs = 0;
    var profileName = "";

    var allEls = doc.getElementsByTagName("*");
    for (var i = 0; i < allEls.length; i++) {
      var el = allEls[i];
      var local = el.localName || el.nodeName.split(":").pop();
      if (local === "Description") {
        for (var j = 0; j < el.attributes.length; j++) {
          var attr = el.attributes[j];
          var aName = attr.localName || attr.name.split(":").pop();
          var val = attr.value;
          if (aName === "RGBTable" && val) {
            rgbTableID = val;
          } else if (aName.indexOf("Table_") === 0 && val) {
            tables[aName] = val;
            tables[aName.toLowerCase()] = val;
          } else if (/^(Exposure2012|Contrast2012|Highlights2012|Shadows2012|Whites2012|Blacks2012|Clarity2012|Vibrance|Saturation|Temperature|Tint|HueAdjustment|SaturationAdjustment|SplitToning)/.test(aName)) {
            sliderAttrs++;
          }
        }
      } else if (local === "Name" && !profileName) {
        var li = el.getElementsByTagName("rdf:li")[0] || el.getElementsByTagName("li")[0];
        if (li && li.textContent) profileName = li.textContent.trim();
      }
    }

    var blob = null;
    if (rgbTableID) {
      blob = tables["Table_" + rgbTableID] || tables["table_" + rgbTableID.toLowerCase()] || null;
    }
    if (!blob) {
      var keys = Object.keys(tables);
      if (keys.length > 0) blob = tables[keys[0]];
    }

    if (!blob) {
      throw {
        code: "XMP_NO_RGBTABLE",
        isSliderPreset: sliderAttrs > 0,
        sliderCount: sliderAttrs,
        profileName: profileName || (filename || "").replace(/\.[^.]+$/, "")
      };
    }

    var raw = decodeACRAscii85(blob);
    if (!raw || raw.length <= 4) {
      throw { code: "XMP_BAD_ASCII85" };
    }

    var uncompSize = readUInt32LE(raw, 0);
    if (uncompSize < 16 || uncompSize > 64 * 1024 * 1024) {
      throw { code: "XMP_BAD_SIZE", size: uncompSize };
    }

    var payload = await zlibInflate(raw.subarray(4));
    if (payload.length < 16) {
      throw { code: "XMP_DEFLATE_FAILED" };
    }

    var version = readUInt32LE(payload, 0);
    var tableType = readUInt32LE(payload, 4);
    var channels = readUInt32LE(payload, 8);
    var dim = readUInt32LE(payload, 12);
    if (version !== 1 || tableType !== 1 || channels !== 3 || dim < 2 || dim > 128) {
      throw { code: "XMP_BAD_HEADER", version: version, tableType: tableType, channels: channels, dim: dim };
    }

    var tableBytes = dim * dim * dim * 6;
    if (payload.length < 16 + tableBytes) {
      throw { code: "XMP_TRUNCATED" };
    }

    var footerOffset = 16 + tableBytes;
    var primaries = payload.length >= footerOffset + 4 ? readUInt32LE(payload, footerOffset) : 0;
    var isLinearGamma = payload.length >= footerOffset + 8 ? readUInt32LE(payload, footerOffset + 4) === 0 : false;

    var data = new Float32Array(dim * dim * dim * 3);
    var denom = dim - 1;
    var offset = 16;
    for (var r = 0; r < dim; r++) {
      var inR = Math.round((r * 65535) / denom);
      for (var g = 0; g < dim; g++) {
        var inG = Math.round((g * 65535) / denom);
        for (var b = 0; b < dim; b++) {
          var inB = Math.round((b * 65535) / denom);
          var dR = payload[offset] | (payload[offset + 1] << 8);
          var dG = payload[offset + 2] | (payload[offset + 3] << 8);
          var dB = payload[offset + 4] | (payload[offset + 5] << 8);
          offset += 6;

          var outR = ((inR + dR) & 0xFFFF) / 65535;
          var outG = ((inG + dG) & 0xFFFF) / 65535;
          var outB = ((inB + dB) & 0xFFFF) / 65535;
          if (isLinearGamma) {
            outR = linearToSRGB(outR);
            outG = linearToSRGB(outG);
            outB = linearToSRGB(outB);
          }
          var dst = ((b * dim + g) * dim + r) * 3;
          data[dst] = clamp01(outR);
          data[dst + 1] = clamp01(outG);
          data[dst + 2] = clamp01(outB);
        }
      }
    }

    var baseName = (filename || "").replace(/\.[^.]+$/, "");
    return {
      format: "xmp",
      lutType: "3D",
      size: dim,
      data: data,
      title: profileName || sanitizeTitle(baseName) || "Adobe Enhanced Profile",
      domainMin: [0, 0, 0],
      domainMax: [1, 1, 1],
      isLinearGamma: isLinearGamma,
      primaries: primaries,
      tableId: rgbTableID || "SAMPLE",
      warnings: []
    };
  }

  /** Build a genuine, spec-compliant Adobe Enhanced Profile (.xmp) from a built-in recipe for 1-click demo. */
  async function generateSampleXMP(recipeKey) {
    var cube = bakeRecipe(recipeKey || "portrait", 17);
    var dim = cube.size;
    var tableBytes = dim * dim * dim * 6;
    var payload = new Uint8Array(16 + tableBytes + 28);
    var view = new DataView(payload.buffer);
    view.setUint32(0, 1, true);   // version
    view.setUint32(4, 1, true);   // tableType
    view.setUint32(8, 3, true);   // channels
    view.setUint32(12, dim, true);

    var denom = dim - 1;
    var offset = 16;
    for (var r = 0; r < dim; r++) {
      var inR = Math.round((r * 65535) / denom);
      for (var g = 0; g < dim; g++) {
        var inG = Math.round((g * 65535) / denom);
        for (var b = 0; b < dim; b++) {
          var inB = Math.round((b * 65535) / denom);
          var src = ((b * dim + g) * dim + r) * 3;
          var outR = Math.round(clamp01(cube.data[src]) * 65535);
          var outG = Math.round(clamp01(cube.data[src + 1]) * 65535);
          var outB = Math.round(clamp01(cube.data[src + 2]) * 65535);
          var dR = (outR - inR) & 0xFFFF;
          var dG = (outG - inG) & 0xFFFF;
          var dB = (outB - inB) & 0xFFFF;
          payload[offset++] = dR & 0xFF; payload[offset++] = (dR >>> 8) & 0xFF;
          payload[offset++] = dG & 0xFF; payload[offset++] = (dG >>> 8) & 0xFF;
          payload[offset++] = dB & 0xFF; payload[offset++] = (dB >>> 8) & 0xFF;
        }
      }
    }
    // Footer: primaries=0 (sRGB), gamma=1 (sRGB)
    view.setUint32(16 + tableBytes, 0, true);
    view.setUint32(16 + tableBytes + 4, 1, true);

    var compressed = await zlibDeflate(payload);
    var combined = new Uint8Array(4 + compressed.length);
    new DataView(combined.buffer).setUint32(0, payload.length, true);
    combined.set(compressed, 4);
    var blob = encodeACRAscii85(combined);
    var tableId = "A1B2C3D4E5F60718293A4B5C6D7E8F90";
    return (
      '<x:xmpmeta xmlns:x="adobe:ns:meta/">\n' +
      ' <rdf:RDF xmlns:rdf="http://www.w3.org/1999/02/22-rdf-syntax-ns#">\n' +
      '  <rdf:Description rdf:about="" xmlns:crs="http://ns.adobe.com/camera-raw-settings/1.0/"\n' +
      '   crs:PresetType="Look"\n' +
      '   crs:RGBTable="' + tableId + '"\n' +
      '   crs:Table_' + tableId + '="' + blob + '">\n' +
      '   <crs:Name><rdf:Alt><rdf:li xml:lang="x-default">' + cube.title + ' (Sample Profile)</rdf:li></rdf:Alt></crs:Name>\n' +
      '  </rdf:Description>\n' +
      ' </rdf:RDF>\n' +
      '</x:xmpmeta>\n'
    );
  }

  // ---------- Fast Pixel Application & RGB Histogram ----------

  function applyCubeToImageData(srcImageData, dstImageData, cube, strength, splitRatio) {
    var src = srcImageData.data;
    var dst = dstImageData.data;
    var w = srcImageData.width;
    var h = srcImageData.height;
    var splitX = splitRatio === undefined ? 0 : Math.round(w * splitRatio);

    if (!cube || strength <= 0) {
      dst.set(src);
      return;
    }

    var lut = cube.data;
    var n = cube.size;
    var maxIdx = n - 1;
    var scale = maxIdx / 255;
    var strideZ = n * n;
    var s = clamp01(strength);
    var invS = 1 - s;

    for (var y = 0; y < h; y++) {
      var rowOff = y * w * 4;
      for (var x = 0; x < w; x++) {
        var p = rowOff + x * 4;
        var sr = src[p], sg = src[p + 1], sb = src[p + 2];
        if (x < splitX) {
          dst[p] = sr;
          dst[p + 1] = sg;
          dst[p + 2] = sb;
          dst[p + 3] = 255;
          continue;
        }
        var rx = sr * scale;
        var gx = sg * scale;
        var bx = sb * scale;
        var x0 = rx | 0, y0 = gx | 0, z0 = bx | 0;
        var x1 = x0 < maxIdx ? x0 + 1 : maxIdx;
        var y1 = y0 < maxIdx ? y0 + 1 : maxIdx;
        var z1 = z0 < maxIdx ? z0 + 1 : maxIdx;
        var fx = rx - x0, fy = gx - y0, fz = bx - z0;
        var wx0 = 1 - fx, wy0 = 1 - fy, wz0 = 1 - fz;

        var i000 = (z0 * strideZ + y0 * n + x0) * 3;
        var i100 = (z0 * strideZ + y0 * n + x1) * 3;
        var i010 = (z0 * strideZ + y1 * n + x0) * 3;
        var i110 = (z0 * strideZ + y1 * n + x1) * 3;
        var i001 = (z1 * strideZ + y0 * n + x0) * 3;
        var i101 = (z1 * strideZ + y0 * n + x1) * 3;
        var i011 = (z1 * strideZ + y1 * n + x0) * 3;
        var i111 = (z1 * strideZ + y1 * n + x1) * 3;

        var w000 = wx0 * wy0 * wz0, w100 = fx * wy0 * wz0;
        var w010 = wx0 * fy * wz0,  w110 = fx * fy * wz0;
        var w001 = wx0 * wy0 * fz,  w101 = fx * wy0 * fz;
        var w011 = wx0 * fy * fz,   w111 = fx * fy * fz;

        var lr = (lut[i000] * w000 + lut[i100] * w100 + lut[i010] * w010 + lut[i110] * w110 +
                  lut[i001] * w001 + lut[i101] * w101 + lut[i011] * w011 + lut[i111] * w111) * 255;
        var lg = (lut[i000 + 1] * w000 + lut[i100 + 1] * w100 + lut[i010 + 1] * w010 + lut[i110 + 1] * w110 +
                  lut[i001 + 1] * w001 + lut[i101 + 1] * w101 + lut[i011 + 1] * w011 + lut[i111 + 1] * w111) * 255;
        var lb = (lut[i000 + 2] * w000 + lut[i100 + 2] * w100 + lut[i010 + 2] * w010 + lut[i110 + 2] * w110 +
                  lut[i001 + 2] * w001 + lut[i101 + 2] * w101 + lut[i011 + 2] * w011 + lut[i111 + 2] * w111) * 255;

        dst[p] = (sr * invS + lr * s + 0.5) | 0;
        dst[p + 1] = (sg * invS + lg * s + 0.5) | 0;
        dst[p + 2] = (sb * invS + lb * s + 0.5) | 0;
        dst[p + 3] = 255;
      }
    }
  }

  function drawHistogram(canvas, imageData) {
    if (!canvas || !imageData) return;
    var ctx = canvas.getContext("2d");
    var w = canvas.width;
    var h = canvas.height;
    var rBins = new Uint32Array(64);
    var gBins = new Uint32Array(64);
    var bBins = new Uint32Array(64);
    var data = imageData.data;
    // Stride by 4 pixels for instant live updates
    for (var i = 0; i < data.length; i += 16) {
      rBins[data[i] >> 2]++;
      gBins[data[i + 1] >> 2]++;
      bBins[data[i + 2] >> 2]++;
    }
    var peak = 1;
    for (var k = 1; k < 63; k++) {
      if (rBins[k] > peak) peak = rBins[k];
      if (gBins[k] > peak) peak = gBins[k];
      if (bBins[k] > peak) peak = bBins[k];
    }
    ctx.clearRect(0, 0, w, h);
    ctx.globalCompositeOperation = "screen";
    var channels = [
      { bins: rBins, color: "rgba(235, 82, 74, 0.72)" },
      { bins: gBins, color: "rgba(72, 199, 116, 0.72)" },
      { bins: bBins, color: "rgba(74, 144, 240, 0.72)" }
    ];
    for (var c = 0; c < channels.length; c++) {
      var bins = channels[c].bins;
      ctx.fillStyle = channels[c].color;
      ctx.beginPath();
      ctx.moveTo(0, h);
      for (var b = 0; b < 64; b++) {
        var bx = (b / 63) * w;
        var bh = Math.min(1, bins[b] / peak) * (h - 4);
        ctx.lineTo(bx, h - bh);
      }
      ctx.lineTo(w, h);
      ctx.closePath();
      ctx.fill();
    }
    ctx.globalCompositeOperation = "source-over";
  }

  function formatBytes(bytes) {
    if (bytes < 1024) return bytes + " B";
    if (bytes < 1024 * 1024) return (bytes / 1024).toFixed(1) + " KB";
    return (bytes / (1024 * 1024)).toFixed(2) + " MB";
  }

  function downloadText(filename, text) {
    var blob = new Blob([text], { type: "text/plain;charset=utf-8" });
    var url = URL.createObjectURL(blob);
    var a = document.createElement("a");
    a.href = url;
    a.download = filename;
    document.body.appendChild(a);
    a.click();
    a.remove();
    setTimeout(function () { URL.revokeObjectURL(url); }, 1000);
  }

  global.LUTEngine = {
    BUILTIN_FILTERS: BUILTIN_FILTERS,
    bakeRecipe: bakeRecipe,
    parseCube: parseCube,
    parseXMP: parseXMP,
    resampleCube: resampleCube,
    computeResampleError: computeResampleError,
    serializeCube: serializeCube,
    decodeFileBuffer: decodeFileBuffer,
    generateSampleXMP: generateSampleXMP,
    applyCubeToImageData: applyCubeToImageData,
    drawHistogram: drawHistogram,
    formatBytes: formatBytes,
    downloadText: downloadText,
    sanitizeTitle: sanitizeTitle
  };
})(typeof window !== "undefined" ? window : globalThis);
