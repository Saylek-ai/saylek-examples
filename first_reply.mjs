// Node.js 22+ with built-in fetch
const key = process.env.SAYLEK_API_KEY;
const model = process.env.SAYLEK_MODEL;
if (!key || !model) {
  console.error("Set SAYLEK_API_KEY and SAYLEK_MODEL first.");
  process.exit(1);
}

try {
  const response = await fetch("https://api.saylek.com/v1/chat/completions", {
    method: "POST",
    redirect: "error",
    signal: AbortSignal.timeout(180_000),
    headers: { Authorization: `Bearer ${key}`, "Content-Type": "application/json" },
    body: JSON.stringify({
      model,
      messages: [{ role: "user", content: "What is a GPU? Answer in one sentence." }],
    }),
  });
  if (!response.ok) {
    console.error(`HTTP ${response.status}. See Troubleshooting in README.md.`);
    process.exit(1);
  }
  const answer = (await response.json()).choices[0].message.content;
  if (typeof answer !== "string" || !answer.trim()) throw new Error();
  const served = response.headers.get("X-Saylek-Served-Model");
  console.log(JSON.stringify({
    answer,
    served_model: served ? decodeURIComponent(served) : null,
  }, null, 2));
} catch {
  console.error("No usable reply. Check connectivity and model availability.");
  process.exitCode = 1;
}
