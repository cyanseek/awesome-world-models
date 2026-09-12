"use strict";

const copy = {
  en: {
    repository: "Repository",
    resourceNotes: "Resource notes",
    resourceIndex: "All resource notes",
    updates: "Catalog updates",
    subscribe: "Subscribe via Atom", eyebrow: "A map of models that predict", headline: "Choose the world-model path that matches your question.",
    lede: "Search a compact bilingual catalog by research role, learning stage, resource type, and public artifact.",
    resources: "curated resources", codeAvailable: "with public code", tracks: "research tracks", catalog: "Catalog", find: "Filter the field",
    clear: "Clear filters", searchLabel: "Search titles and bilingual summaries", searchPlaceholder: "Try “planning”, “视频”, or “Dreamer”",
    trackLabel: "Track", allTracks: "All tracks", levelLabel: "Learning path", allLevels: "All levels", start: "Start", deepen: "Deepen", build: "Build",
    kindLabel: "Resource type", allKinds: "All types", artifactLabel: "Public artifact", allArtifacts: "Any artifact",
    shortcut: "Press / to focus search. Filters are reflected in the URL so you can share a view.", loading: "Loading catalog…",
    emptyTitle: "No matching resources", emptyText: "Try a broader search or clear one of the filters.",
    boundary: "Plausible video, useful representations, correct dynamics, and better control are different claims.",
    contribute: "Propose a resource or correction", companion: "VLA companion", reviewed: "Reviewed",
    matches: (count) => `${count} ${count === 1 ? "resource" : "resources"}`,
  },
  zh: {
    repository: "代码仓库",
    resourceNotes: "资源阅读卡",
    resourceIndex: "全部资源阅读卡",
    updates: "目录更新",
    subscribe: "通过 Atom 订阅", eyebrow: "预测式模型的路线地图", headline: "选择与你的问题真正对应的世界模型路线。",
    lede: "按研究角色、学习阶段、资源类型和公开产物检索紧凑的双语目录。",
    resources: "项精选资源", codeAvailable: "项提供公开代码", tracks: "个研究方向", catalog: "资源目录", find: "筛选领域资源",
    clear: "清除筛选", searchLabel: "搜索标题与中英文摘要", searchPlaceholder: "试试“规划”、“video”或“Dreamer”",
    trackLabel: "研究方向", allTracks: "全部方向", levelLabel: "学习路径", allLevels: "全部阶段", start: "入门", deepen: "深入", build: "动手",
    kindLabel: "资源类型", allKinds: "全部类型", artifactLabel: "公开产物", allArtifacts: "任意产物",
    shortcut: "按 / 聚焦搜索框。筛选条件会写入 URL，便于分享当前视图。", loading: "正在加载目录……",
    emptyTitle: "没有匹配的资源", emptyText: "请尝试更宽泛的关键词，或清除一个筛选条件。",
    boundary: "画面合理、表征有用、动力学正确和控制提升是不同主张。",
    contribute: "建议资源或纠错", companion: "VLA 配套指南", reviewed: "核对日期", matches: (count) => `${count} 项资源`,
  },
};

const labels = {
  level: { en: { start: "Start", deepen: "Deepen", build: "Build" }, zh: { start: "入门", deepen: "深入", build: "动手" } },
  kind: {
    en: { benchmark: "Benchmark", dataset: "Dataset", method: "Method", model: "Model", paper: "Paper", report: "Report", tool: "Tool" },
    zh: { benchmark: "基准", dataset: "数据集", method: "方法", model: "模型", paper: "论文", report: "报告", tool: "工具" },
  },
  artifact: {
    en: { benchmark: "benchmark", dataset: "data", docs: "docs", paper: "paper", project: "project", "public-code": "code", report: "report", weights: "weights" },
    zh: { benchmark: "基准", dataset: "数据", docs: "文档", paper: "论文", project: "主页", "public-code": "代码", report: "报告", weights: "权重" },
  },
  link: {
    en: { code: "Code", data: "Data", docs: "Docs", paper: "Paper", project: "Project", report: "Report", weights: "Weights" },
    zh: { code: "代码", data: "数据", docs: "文档", paper: "论文", project: "主页", report: "报告", weights: "权重" },
  },
};

const ids = ["language", "search", "track", "level", "kind", "artifact", "clear", "results", "empty", "result-count", "reviewed", "results-section", "resource-count", "code-count", "track-count"];
const elements = Object.fromEntries(ids.map((id) => [id, document.getElementById(id)]));
let catalog;
let language = localStorage.getItem("awesome-world-models-language") || (navigator.language.toLowerCase().startsWith("zh") ? "zh" : "en");

function populateSelect(select, values, getLabel) {
  const current = select.value;
  while (select.options.length > 1) select.remove(1);
  values.forEach((value) => {
    const option = document.createElement("option");
    option.value = value;
    option.textContent = getLabel(value);
    select.append(option);
  });
  select.value = current;
}

function applyLanguage(shouldRender = true) {
  document.documentElement.lang = language === "zh" ? "zh-CN" : "en";
  document.querySelectorAll("[data-i18n]").forEach((node) => {
    const value = copy[language][node.dataset.i18n];
    if (typeof value === "string") node.textContent = value;
  });
  elements.language.textContent = language === "zh" ? "English" : "中文";
  elements.search.placeholder = copy[language].searchPlaceholder;
  if (!catalog) return;
  populateSelect(elements.track, catalog.tracks.map((track) => track.id), (id) => {
    const track = catalog.tracks.find((value) => value.id === id);
    return track[language === "zh" ? "label_zh" : "label_en"];
  });
  populateSelect(elements.kind, [...new Set(catalog.items.map((item) => item.kind))].sort(), (kind) => labels.kind[language][kind]);
  populateSelect(elements.artifact, [...new Set(catalog.items.flatMap((item) => item.artifacts))].sort(), (artifact) => labels.artifact[language][artifact]);
  if (shouldRender) render();
}

function searchableText(item) {
  const track = catalog.tracks.find((value) => value.id === item.track);
  return [item.title, item.summary_en, item.summary_zh, track.label_en, track.label_zh, item.kind, item.level, ...item.artifacts].join(" ").toLocaleLowerCase();
}

function externalLink(url, text) {
  const link = document.createElement("a");
  link.href = url;
  link.target = "_blank";
  link.rel = "noopener noreferrer";
  link.textContent = text;
  return link;
}

function createCard(item) {
  const card = document.createElement("article");
  card.className = "card";
  const meta = document.createElement("div");
  meta.className = "card-meta";
  [item.year, labels.kind[language][item.kind], labels.level[language][item.level]].forEach((value) => {
    const badge = document.createElement("span"); badge.textContent = value; meta.append(badge);
  });
  const title = document.createElement("h2");
  const primary = item.links.find((link) => link.label === "project") || item.links.find((link) => link.label === "paper") || item.links[0];
  title.append(externalLink(primary.url, item.title));
  const track = catalog.tracks.find((value) => value.id === item.track);
  const trackName = document.createElement("p"); trackName.className = "track-name"; trackName.textContent = track[language === "zh" ? "label_zh" : "label_en"];
  const summary = document.createElement("p"); summary.className = "summary"; summary.textContent = item[language === "zh" ? "summary_zh" : "summary_en"];
  const artifacts = document.createElement("div"); artifacts.className = "artifact-list";
  item.artifacts.forEach((artifact) => { const badge = document.createElement("span"); badge.textContent = labels.artifact[language][artifact]; artifacts.append(badge); });
  const links = document.createElement("div"); links.className = "link-list";
  item.links.forEach((link) => links.append(externalLink(link.url, labels.link[language][link.label])));
  const notes = document.createElement("a");
  notes.href = `resources/${item.id}.html`;
  notes.textContent = copy[language].resourceNotes;
  links.append(notes);
  card.append(meta, title, trackName, summary, artifacts, links);
  return card;
}

function syncUrl() {
  const params = new URLSearchParams();
  [["q", elements.search.value.trim()], ["track", elements.track.value], ["level", elements.level.value], ["kind", elements.kind.value], ["artifact", elements.artifact.value]].forEach(([key, value]) => { if (value) params.set(key, value); });
  history.replaceState(null, "", `${location.pathname}${params.size ? `?${params}` : ""}${location.hash}`);
}

function render() {
  const query = elements.search.value.trim().toLocaleLowerCase();
  const matches = catalog.items.filter((item) => (!query || searchableText(item).includes(query))
    && (!elements.track.value || item.track === elements.track.value)
    && (!elements.level.value || item.level === elements.level.value)
    && (!elements.kind.value || item.kind === elements.kind.value)
    && (!elements.artifact.value || item.artifacts.includes(elements.artifact.value)));
  elements.results.replaceChildren(...matches.map(createCard));
  elements.empty.hidden = matches.length !== 0;
  elements["result-count"].textContent = copy[language].matches(matches.length);
  elements.reviewed.textContent = `${copy[language].reviewed}: ${catalog.project.updated}`;
  elements["results-section"].setAttribute("aria-busy", "false");
  syncUrl();
}

function restoreFilters() {
  const params = new URLSearchParams(location.search);
  elements.search.value = params.get("q") || "";
  ["track", "level", "kind", "artifact"].forEach((key) => {
    const value = params.get(key);
    if (value && [...elements[key].options].some((option) => option.value === value)) elements[key].value = value;
  });
}

async function load() {
  try {
    const response = await fetch("catalog.json", { cache: "no-cache" });
    if (!response.ok) throw new Error(`HTTP ${response.status}`);
    catalog = await response.json();
    elements["resource-count"].textContent = catalog.items.length;
    elements["code-count"].textContent = catalog.items.filter((item) => item.artifacts.includes("public-code")).length;
    elements["track-count"].textContent = catalog.tracks.length;
    applyLanguage(false); restoreFilters(); render();
  } catch (error) {
    elements["result-count"].textContent = language === "zh" ? "目录加载失败，请刷新页面。" : "The catalog could not be loaded. Please refresh.";
    elements["results-section"].setAttribute("aria-busy", "false");
  }
}

elements.language.addEventListener("click", () => { language = language === "zh" ? "en" : "zh"; localStorage.setItem("awesome-world-models-language", language); applyLanguage(); });
[elements.search, elements.track, elements.level, elements.kind, elements.artifact].forEach((element) => element.addEventListener("input", render));
elements.clear.addEventListener("click", () => { elements.search.value = ""; [elements.track, elements.level, elements.kind, elements.artifact].forEach((element) => { element.value = ""; }); render(); elements.search.focus(); });
document.addEventListener("keydown", (event) => { if (event.key === "/" && document.activeElement?.tagName !== "INPUT") { event.preventDefault(); elements.search.focus(); } });

applyLanguage();
load();
