// Copyright (c) 2026 SilenceXSJ
// SPDX-License-Identifier: GPL-3.0-only
// Modified 2026-12-23 for the unofficial MiOS TFT port. See LICENSE and NOTICE.
() => {
  const canvas = document.createElement("canvas");
  canvas.width = 1264;
  canvas.height = 1168;
  const ctx = canvas.getContext("2d");
  ctx.fillStyle = "#090f17";
  ctx.fillRect(0, 0, canvas.width, canvas.height);
  const label = (text, x, y, size, color, weight, align = "left") => {
    ctx.textAlign = align;
    ctx.font = weight + " " + size + 'px "PingFang SC","Helvetica Neue",sans-serif';
    ctx.fillStyle = color;
    ctx.fillText(text, x, y);
  };
  label("EVA  /  六档波形对照", 30, 43, 29, "#f9fbfe", 700);
  label("同一输入  /  2 倍原始像素    48 km/h    1,850 W    电量 86%",
        1234, 42, 19, "#adc0d4", 500, "right");
  ctx.fillStyle = "#243445";
  ctx.fillRect(30, 61, 1204, 1);
  label("Swift 原版", 140, 95, 22, "#b7dcfb", 650);
  label("当前安装包  /  作者 SDK", 698, 95, 22, "#97efcd", 650);
  const rows = [
    ["A", "神经脉冲", "#92dbff"],
    ["E", "LCL 双波", "#5ceacc"],
    ["D", "频谱双波", "#ff9661"],
    ["S", "同步双波", "#f4cd66"],
    ["X1", "独立尖柱", "#cf9aff"],
    ["X2", "三角波", "#ff7075"],
  ];
  rows.forEach(([gear, name, ink], i) => {
    const y = 110 + i * 174;
    label(gear, 30, y + 75, 34, ink, 750);
    label(name, 30, y + 105, 18, "#d3dfeb", 500);
    ctx.strokeStyle = "#2d3d4c";
    ctx.lineWidth = 1;
    for (const x of [140, 698]) ctx.strokeRect(x - 0.5, y - 0.5, 537, 157);
  });
  return canvas.toDataURL("image/png").split(",")[1];
}
