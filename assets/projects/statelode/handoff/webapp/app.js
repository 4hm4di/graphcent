(() => {
  const D = window.SL, I = window.SLI, $ = (s, r = document) => r.querySelector(s), main = $("#main"), sheet = $("#sheet"), say = $("#say");
  const esc = s => String(s).replace(/[&<>"]/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
  const ic = n => `<svg class="sl-icon" viewBox="0 0 24 24" aria-hidden="true">${I[n]}</svg>`;
  const ag = id => (D.agents.find(a => a.id === id) || { name: "No agent yet" }).name, task = id => D.tasks.find(t => t.id === id), label = s => D.status.find(x => x[0] === s)[1];
  const col = s => `--c:var(--sl-status-${s})`;
  const on = () => D.agents.filter(a => a.on), VIEWS = [["board", "Board"], ["list", "List"], ["timeline", "Timeline"], ["analytics", "Analytics"], ["agents", "Agents"]];
  let view = "board", filter = "", timer, from;
  const shown = () => D.tasks.filter(t => !filter || t.a === filter);
  const bar = t => `<div class="g-bar g-dots${t.live ? " is-live" : ""}" style="--v:${Math.round(t.c[0] / t.c[1] * 100)}%"><i></i>${t.live ? "<b></b>" : ""}</div>`;

  function head() {
    $("#tabs").innerHTML = VIEWS.map(([k, n]) => `<a class="g-tab" href="#${k}"${k === view ? ' aria-current="page"' : ""}>${n}${k === "agents" ? `<span class="g-n">${on().length}</span>` : ""}</a>`).join("");
    const hrs = ["09:00", "", "10:00", "", "11:00", "", "12:00", "", "13:00", "", "14:00", ""];
    $("#day").innerHTML = on().map(a => {
      const c = hrs.map((_, i) => { const w = a.day.some(([s, e]) => i >= s && i <= e); return `<i class="${w ? (i === 11 && D.tasks.some(t => t.live && t.a === a.id) ? "n" : "w") : ""}"></i>`; }).join("");
      const lt = D.tasks.find(t => t.live && t.a === a.id);
      return `<div role="img" aria-label="${a.name} today: ${lt ? "working on " + lt.id + " now" : "not working right now"}"><span>${a.name}</span>${c}</div>`;
    }).join("") + `<div class="a-hours" aria-hidden="true"><span></span>${hrs.map((h, i) => i % 4 ? "<span></span>" : `<span>${h}</span>`).join("")}</div>`;
  }
  const filters = () => `<div class="a-filt" role="group" aria-label="Filter by agent"><button data-f="" aria-pressed="${!filter}">Everyone</button>${on().map(a => `<button data-f="${a.id}" aria-pressed="${filter === a.id}">${a.name}</button>`).join("")}</div>`;
  const card = t => `<li><button class="g-card a-task${t.live ? " is-live" : ""}" data-t="${t.id}" draggable="true"><span class="r"><span class="m">// ${t.id}</span><span class="g-tag">${esc(t.tag)}</span></span><span class="t">${esc(t.t)}</span>${t.c[0] && t.s !== "done" ? bar(t) : ""}<span class="r"><span class="m">${ag(t.a)}</span>${t.live ? `<span class="a-live"><i class="g-dot g-blink"></i>${t.q ? "Needs you" : "Working"}</span>` : `<span class="m">${t.o}</span>`}</span></button></li>`;
  const V = {
    board: () => `<div class="a-bar"><h2>Board</h2>${filters()}</div><div class="a-board" tabindex="0" aria-label="Board">${D.status.map(([k, n]) => { const l = shown().filter(t => t.s === k); return `<section class="a-col" data-s="${k}"><h3><i class="g-dot" style="${col(k)}"></i>${n}<span>[${l.length}]</span></h3><ul class="g-dots">${l.map(card).join("")}</ul></section>`; }).join("")}</div>`,
    list: () => `<div class="a-bar"><h2>List</h2>${filters()}</div><div class="a-scroll" tabindex="0" aria-label="Tasks"><table><thead><tr><th>ID</th><th>Task</th><th>Status</th><th>Agent</th><th>Owner</th><th>Checks</th></tr></thead><tbody>${shown().map(t => `<tr><td class="g-mono g-muted">${t.id}</td><td><button data-t="${t.id}">${esc(t.t)}</button></td><td><span class="a-s"><i class="g-dot${t.live ? " g-blink" : ""}" style="${t.live ? "" : col(t.s)}"></i>${label(t.s)}</span></td><td>${ag(t.a)}</td><td>${t.o}</td><td class="g-mono">${t.c[0]}/${t.c[1]}</td></tr>`).join("")}</tbody></table></div>`,
    timeline: () => `<div class="a-bar"><h2>Timeline</h2>${filters()}</div><div class="a-scroll" tabindex="0" aria-label="Timeline"><div class="a-tl"><div class="l g-mono g-muted">December</div><div class="d">${Array.from({ length: 14 }, (_, i) => `<span${i === 6 ? ' class="now" aria-current="date"' : ""}>${i + 17}</span>`).join("")}</div>${shown().map(t => `<div class="l">${esc(t.t)}</div><div class="k"><button class="${t.live ? "is-live" : ""}" data-t="${t.id}" style="${col(t.s)};left:${(t.d[0] - 17) / 14 * 100}%;width:${(t.d[1] - t.d[0] + 1) / 14 * 100}%" aria-label="${esc(t.t)}, ${t.d[0]} to ${t.d[1]} December, ${label(t.s)}">${t.id}</button></div>`).join("")}</div></div>`,
    analytics: () => {
      const w = D.week, k = ["claude", "codex", "cursor"], sum = a => a.reduce((x, y) => x + y, 0), C = { claude: "var(--sl-text)", codex: "var(--sl-status-review)", cursor: "var(--sl-status-progress)" }, tot = sum(k.map(x => sum(w[x])));
      const ck = D.tasks.reduce((x, t) => [x[0] + t.c[0], x[1] + t.c[1]], [0, 0]);
      return `<div class="a-bar"><h2>Analytics</h2><span class="g-mono g-muted">17 to 23 December</span></div><dl class="a-an"><div><dd>${tot}</dd><dt>Checks finished this week</dt></div><div><dd>${D.tasks.filter(t => t.s === "done").length}</dd><dt>Tasks done</dt></div><div><dd>${D.tasks.filter(t => t.s === "review").length}</dd><dt>Waiting for review</dt></div><div><dd>${ck[0]}/${ck[1]}</dd><dt>Checks done in this sprint</dt></div></dl><div class="a-ch"><div class="top"><h3>Checks finished each day</h3><div class="a-key">${k.map(x => `<span><i class="g-dot" style="--c:${C[x]}"></i>${ag(x)} ${sum(w[x])}</span>`).join("")}</div></div><div class="a-days">${w.days.map((d, i) => `<div role="img" aria-label="${d}: ${k.map(x => ag(x) + " " + w[x][i]).join(", ")}"><div>${k.map(x => `<i style="--c:${C[x]}" title="${ag(x)}: ${w[x][i]}">${"<b></b>".repeat(w[x][i])}</i>`).join("")}</div><p>${d}</p></div>`).join("")}</div></div>`;
    },
    agents: () => `<div class="a-ags" style="padding-top:28px"><div><h2 class="sl-h2" style="font-weight:500;letter-spacing:-.03em">Agents</h2><p>Every agent here reads and updates the same board.</p><ul class="a-agl">${D.agents.map(a => { const t = D.tasks.find(t => t.live && t.a === a.id); return `<li><h3>${a.name}</h3><p>${t ? "Working on " + t.id : a.on ? "Connected" : "Not connected"}</p>${a.on ? `<span class="g-tag${t ? " g-tag-live" : ""}">${t ? "Live" : "Ready"}</span>` : `<a class="g-btn g-btn-box g-btn-sm" href="#connect">Connect</a>`}</li>`; }).join("")}</ul></div><div id="connect"><h2 class="sl-h2" style="font-weight:500;letter-spacing:-.03em">Connect an agent</h2><p>Paste this into your coding agent. It sets up MCP and walks you through sign-in.</p><div class="g-dots a-how"><div class="g-code"><div><span>Setup prompt</span><button data-copy>Copy</button></div><pre><em># Sample. Use the prompt from your StateLode docs.</em>
Connect this project to <b>StateLode</b> over MCP.
Guide me through sign-in, then show me
the tasks on my <b>Atlas</b> board.</pre></div></div></div></div>`
  };
  function draw() { head(); main.innerHTML = V[view](); document.title = `${VIEWS.find(v => v[0] === view)[1]}, Atlas, StateLode`; }
  function tell(m, undo) { clearTimeout(timer); say.innerHTML = `<p><span></span>${undo ? "<button>Undo</button>" : ""}</p>`; $("span", say).textContent = m; if (undo) $("button", say).onclick = () => { undo(); say.innerHTML = ""; }; timer = setTimeout(() => say.innerHTML = "", 6000); }
  function move(t, s) { if (t.s === s) return; const o = t.s, l = t.live; t.s = s; if (s !== "progress") t.live = false; draw(); if (!sheet.hidden) open(t.id, 1); tell(`${t.id} moved to ${label(s)}.`, () => { t.s = o; t.live = l; draw(); if (!sheet.hidden) open(t.id, 1); }); }
  function open(id, keep) {
    const t = task(id); if (!t) return; if (!keep) from = document.activeElement;
    sheet.innerHTML = `<header><span>// ${t.id}</span><button id="x">Close ${ic("close")}</button></header><div class="b"><h2 id="st">${esc(t.t)}</h2><p>${esc(t.x)}</p><div class="a-f"><label><span>Status</span><select id="ss">${D.status.map(([k, n]) => `<option value="${k}"${k === t.s ? " selected" : ""}>${n}</option>`).join("")}</select></label><label><span>Agent</span><select id="sa"><option value="">No agent yet</option>${on().map(a => `<option value="${a.id}"${a.id === t.a ? " selected" : ""}>${a.name}</option>`).join("")}</select></label><div><span>Owner</span><strong>${t.o}</strong></div><div><span>Area</span><strong>${esc(t.tag)}</strong></div></div>
      ${t.q ? `<div class="a-ask"><span class="a-live"><i class="g-dot g-blink"></i>${ag(t.a)} needs an answer</span><h3>${t.q.t}</h3><div class="o">${t.q.o.map((o, i) => `<button class="g-btn g-btn-sm${i ? " g-btn-box" : ""}" data-q="${o}">${o}</button>`).join("")}</div></div>` : ""}
      <h3 class="g-rule">Checks</h3><div class="a-ck"><span>${t.c[0]} of ${t.c[1]} done</span></div>${bar(t)}
      <h3 class="g-rule">History</h3>${t.h ? `<ol class="a-hist">${t.h.map((h, i) => `<li class="${h[2] === "Next" ? "next" : t.live && i === t.h.length - 1 ? "now" : ""}"><h4>${h[0]}<time>${h[2]}</time></h4><p>${esc(h[1])}</p></li>`).join("")}</ol>` : `<p style="color:var(--sl-muted)">Nothing yet. Notes from you and your agents show up here.</p>`}</div>`;
    sheet.hidden = false; $("#x").onclick = close; if (!keep) $("#x").focus();
    $("#ss").onchange = e => move(t, e.target.value);
    $("#sa").onchange = e => { t.a = e.target.value || null; t.live = false; if (t.a) (t.h = t.h || []).push([ag(t.a), "Took over this task, with all notes and history.", "Now"]); draw(); open(id, 1); tell(t.a ? `${t.id} handed to ${ag(t.a)}.` : `${t.id} has no agent now.`); };
    sheet.querySelectorAll("[data-q]").forEach(b => b.onclick = () => { (t.h = t.h || []).push(["You", `Answered: ${b.dataset.q}.`, "Now"]); delete t.q; draw(); open(id, 1); $("#x").focus(); tell(`Answer sent to ${ag(t.a)}.`); });
  }
  function close() { sheet.hidden = true; sheet.innerHTML = ""; if (/^#ATL/.test(location.hash)) history.replaceState(0, "", "#" + view); const id = from && from.dataset && from.dataset.t; (id && $(`[data-t="${id}"]`) || from || main).focus(); }
  function form() {
    from = $("#new"); sheet.innerHTML = `<header><span>// New task</span><button id="x">Close ${ic("close")}</button></header><form class="b" novalidate><h2 id="st" style="margin-bottom:24px">New task</h2><label class="a-formrow">What needs doing?<input id="ft" aria-describedby="fe" autocomplete="off"><span class="a-err" id="fe" aria-live="polite"></span></label><label class="a-formrow">Agent<select id="fa"><option value="">No agent yet</option>${on().map(a => `<option value="${a.id}">${a.name}</option>`).join("")}</select></label><button class="g-btn">Create task</button></form>`;
    sheet.hidden = false; $("#x").onclick = close; $("#ft").focus(); $("#ft").oninput = () => $("#fe").textContent = "";
    $("form", sheet).onsubmit = e => { e.preventDefault(); const v = $("#ft").value.trim(); if (!v) { $("#fe").textContent = "Give the task a name first."; $("#ft").focus(); return; } const id = "ATL-" + (Math.max(...D.tasks.map(t => +t.id.slice(4))) + 1); D.tasks.unshift({ id, t: v, tag: "New", s: "backlog", a: $("#fa").value || null, o: "You", c: [0, 1], d: [23, 25], x: "Add the details your agent needs to start." }); view = "board"; filter = ""; close(); draw(); tell(`${id} created.`); };
  }
  function route() { const h = location.hash.slice(1); if (V[h]) { view = h; if (!sheet.hidden) { sheet.hidden = true; } draw(); } else if (h === "connect") { view = "agents"; draw(); $("#connect").scrollIntoView(); } else { draw(); if (task(h)) open(h); } }
  document.addEventListener("click", e => {
    const t = e.target.closest("[data-t]"), f = e.target.closest("[data-f]"), c = e.target.closest("[data-copy]");
    if (t) open(t.dataset.t); if (f) { filter = f.dataset.f; draw(); $(`[data-f="${filter}"]`).focus(); }
    if (c) (navigator.clipboard ? navigator.clipboard.writeText(c.closest(".g-code").querySelector("pre").textContent) : Promise.reject()).then(() => c.textContent = "Copied", () => c.textContent = "Select and copy").finally(() => setTimeout(() => c.textContent = "Copy", 1600));
  });
  document.addEventListener("keydown", e => { if (e.key === "Escape" && !sheet.hidden) close(); });
  document.addEventListener("dragstart", e => { const t = e.target.closest && e.target.closest("[data-t]"); if (t) { e.dataTransfer.setData("text/plain", t.dataset.t); e.dataTransfer.effectAllowed = "move"; t.classList.add("drag"); } });
  document.addEventListener("dragend", () => document.querySelectorAll(".drag,.over").forEach(x => x.classList.remove("drag", "over")));
  document.addEventListener("dragover", e => { const c = e.target.closest && e.target.closest("[data-s]"); document.querySelectorAll(".over").forEach(x => x !== c && x.classList.remove("over")); if (c) { e.preventDefault(); c.classList.add("over"); } });
  document.addEventListener("drop", e => { const c = e.target.closest && e.target.closest("[data-s]"); if (c) { e.preventDefault(); const t = task(e.dataTransfer.getData("text/plain")); if (t) move(t, c.dataset.s); } });
  $("#new").onclick = form;
  let dark = document.documentElement.dataset.theme ? document.documentElement.dataset.theme === "dark" : matchMedia("(prefers-color-scheme: dark)").matches; const th = () => { document.documentElement.dataset.theme = dark ? "dark" : "light"; $("#theme").textContent = dark ? "Light" : "Dark"; }; th(); $("#theme").onclick = () => { dark = !dark; th(); };
  addEventListener("hashchange", route); route();
})();
