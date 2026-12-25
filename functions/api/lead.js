// Cloudflare Pages Function: POST /api/lead
// Sends contact-form requests by email through Resend.
// Environment variables (Cloudflare Pages > Settings > Variables and secrets):
//   RESEND_API_KEY  (secret)  Resend API key
//   LEAD_TO_EMAIL             inbox that receives the requests
//   LEAD_FROM_EMAIL           sender on a domain verified in Resend, e.g. "Lauderdale Mold Pros <leads@moldremovalfortlauderdalefl.us>"

const MAX = { name: 80, phone: 20, zip: 5, service: 80, message: 1500 };

function clean(v, n) {
  return String(v || "").replace(/[\u0000-\u001f\u007f]/g, " ").trim().slice(0, n);
}
function esc(s) {
  return s.replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
}
function reply(request, ok, status, error) {
  const wantsJson = (request.headers.get("Accept") || "").includes("application/json");
  if (wantsJson) {
    return new Response(JSON.stringify(ok ? { ok: true } : { ok: false, error }), {
      status, headers: { "Content-Type": "application/json", "Cache-Control": "no-store" },
    });
  }
  return Response.redirect(new URL(ok ? "/thank-you/" : "/contact/", request.url).toString(), 303);
}

export async function onRequestPost({ request, env }) {
  let form;
  try {
    form = await request.formData();
  } catch {
    return reply(request, false, 400, "bad_request");
  }
  // Honeypot: real visitors never fill this field. Pretend success for bots.
  if (clean(form.get("company"), 200)) return reply(request, true, 200);

  const d = {};
  for (const k of Object.keys(MAX)) d[k] = clean(form.get(k), MAX[k]);
  const digits = d.phone.replace(/\D/g, "");
  if (!d.name || digits.length < 10 || !/^\d{5}$/.test(d.zip) || !d.service || form.get("consent") !== "yes") {
    return reply(request, false, 422, "invalid");
  }
  if (!env.RESEND_API_KEY || !env.LEAD_TO_EMAIL || !env.LEAD_FROM_EMAIL) {
    return reply(request, false, 500, "not_configured");
  }

  const when = new Date().toLocaleString("en-US", { timeZone: "America/New_York" });
  const rows = [
    ["Name", d.name], ["Phone", d.phone], ["ZIP", d.zip], ["Service", d.service],
    ["Message", d.message || "(none)"], ["Consent to call/text", "Yes"], ["Received (Eastern time)", when],
    ["Page", request.headers.get("Referer") || "/contact/"],
  ];
  const html = "<h2>New mold request</h2><table cellpadding='6'>" +
    rows.map(([k, v]) => `<tr><td><b>${esc(k)}</b></td><td>${esc(v)}</td></tr>`).join("") + "</table>";
  const text = rows.map(([k, v]) => `${k}: ${v}`).join("\n");

  const res = await fetch("https://api.resend.com/emails", {
    method: "POST",
    headers: { Authorization: `Bearer ${env.RESEND_API_KEY}`, "Content-Type": "application/json" },
    body: JSON.stringify({
      from: env.LEAD_FROM_EMAIL,
      to: env.LEAD_TO_EMAIL.split(",").map((s) => s.trim()).filter(Boolean),
      subject: `Mold request: ${d.service} (${d.zip})`,
      html, text,
    }),
  });
  if (!res.ok) return reply(request, false, 502, "send_failed");
  return reply(request, true, 200);
}

export function onRequest() {
  return new Response("Method not allowed", { status: 405, headers: { Allow: "POST" } });
}
