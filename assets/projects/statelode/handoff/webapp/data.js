/* Sample data. Replace with the board from your API. */
window.SL = {
  now: "14:30",
  agents: [
    { id: "claude", name: "Claude Code", on: true, day: [[3, 7], [9, 11]], live: "ATL-126" },
    { id: "codex", name: "Codex", on: true, day: [[1, 3], [5, 6], [10, 11]], live: "ATL-130" },
    { id: "cursor", name: "Cursor", on: true, day: [[0, 2], [6, 9]], live: null },
    { id: "opencode", name: "OpenCode", on: false }, { id: "windsurf", name: "Windsurf", on: false }, { id: "antigravity", name: "Antigravity", on: false }
  ],
  status: [["backlog", "Backlog"], ["progress", "In progress"], ["review", "In review"], ["done", "Done"]],
  tasks: [
    { id: "ATL-128", t: "Add passkey sign-in", tag: "Auth", s: "backlog", a: "cursor", o: "Mia", c: [0, 5], d: [23, 28], x: "Let people sign in with a passkey, and keep email links as the fallback." },
    { id: "ATL-131", t: "Limit API requests by key", tag: "API", s: "backlog", a: null, o: "Mia", c: [0, 4], d: [26, 30], x: "Each key gets its own limit, with a clear error when it runs out." },
    { id: "ATL-126", t: "Fix duplicate webhooks", tag: "API", s: "progress", a: "claude", o: "Mia", c: [3, 6], d: [21, 24], live: true, x: "Some payment webhooks arrive twice after a timeout. Send each one once, even when a retry overlaps.",
      q: { t: "Should a retry use the same payment ID?", o: ["Same ID", "New ID"] },
      h: [["Claude Code", "Found the retry that sends the webhook a second time.", "13:20"], ["Claude Code", "Added a check before each send. 3 of 6 tests pass.", "14:05"]] },
    { id: "ATL-130", t: "Export invoices as PDF", tag: "Billing", s: "progress", a: "codex", o: "Mia", c: [2, 5], d: [22, 26], live: true, x: "Add a download button to each invoice, with the company details from settings.", h: [["Codex", "Built the PDF layout and started on totals.", "14:10"]] },
    { id: "ATL-121", t: "Retry failed payments", tag: "Billing", s: "review", a: "codex", o: "Mia", c: [6, 6], d: [18, 23], x: "Retry a payment that timed out, without charging the customer twice.",
      h: [["Claude Code", "Added retries for payments that time out.", "Mon 10:40"], ["Codex", "Picked it up and tested the same payment twice. One charge went through.", "Today 11:15"], ["Mia", "Will review before it ships.", "Next"]] },
    { id: "ATL-119", t: "Refresh invite emails", tag: "Dashboard", s: "review", a: "cursor", o: "Mia", c: [4, 4], d: [19, 23], x: "New layout and shorter copy for team invites.", h: [["Cursor", "Rebuilt the email and checked it in light and dark.", "Today 10:20"]] },
    { id: "ATL-115", t: "Paginate event logs", tag: "API", s: "done", a: "codex", o: "Mia", c: [6, 6], d: [17, 21], x: "Load event logs 50 at a time." },
    { id: "ATL-117", t: "Ship dark mode", tag: "Dashboard", s: "done", a: "cursor", o: "Mia", c: [5, 5], d: [17, 22], x: "Dark theme across the whole dashboard." },
    { id: "ATL-112", t: "Rotate expired API keys", tag: "Auth", s: "done", a: "claude", o: "Mia", c: [3, 3], d: [17, 19], x: "Replace keys that are past their end date and tell the owner." }
  ],
  week: { days: ["Thu 17", "Fri 18", "Sat 19", "Sun 20", "Mon 21", "Tue 22", "Wed 23"], claude: [3, 5, 1, 0, 6, 4, 5], codex: [2, 3, 0, 0, 4, 5, 3], cursor: [4, 2, 0, 1, 3, 5, 2] }
};
