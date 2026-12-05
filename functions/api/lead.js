// Cloudflare Pages Function: POST /api/lead
// Sends the contact-form request by email through Resend.
// Environment variables (Cloudflare Pages > Settings > Variables):
//   RESEND_API_KEY  - Resend API key (secret)
//   LEAD_TO_EMAIL   - inbox that receives service requests
//   LEAD_FROM_EMAIL - verified sender, e.g. "ComfortRoute <leads@comfortroute.us>"

const json = (data, status = 200) =>
  new Response(JSON.stringify(data), { status, headers: { "Content-Type": "application/json", "Cache-Control": "no-store" } });

const clean = (v, max) => String(v || "").replace(/[\u0000-\u001f\u007f]/g, " ").trim().slice(0, max);
const esc = (s) => s.replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));

export async function onRequestPost({ request, env }) {
  let body;
  try { body = await request.json(); } catch { return json({ error: "Invalid request." }, 400); }

  if (body.company_website) return json({ ok: true }); // honeypot: silently accept bots

  const lead = {
    name: clean(body.name, 80),
    phone: clean(body.phone, 20),
    email: clean(body.email, 120),
    zip: clean(body.zip, 5),
    service: clean(body.service, 60),
    message: clean(body.message, 1500),
    consent: body.consent === "yes",
  };

  if (!lead.name || !/^[0-9()+\-.\s]{7,20}$/.test(lead.phone) || !/^\d{5}$/.test(lead.zip) || !lead.service)
    return json({ error: "Please fill in your name, phone, ZIP code and the service you need." }, 422);
  if (!lead.consent) return json({ error: "Please tick the consent box so we can contact you." }, 422);
  if (lead.email && !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(lead.email)) return json({ error: "Please check your email address." }, 422);

  if (!env.RESEND_API_KEY || !env.LEAD_TO_EMAIL || !env.LEAD_FROM_EMAIL)
    return json({ error: "The form is not configured yet. Please try again later." }, 503);

  const when = new Date().toISOString();
  const ip = request.headers.get("CF-Connecting-IP") || "";
  const page = request.headers.get("Referer") || "";
  const rows = [
    ["Name", lead.name], ["Phone", lead.phone], ["Email", lead.email || "-"], ["ZIP", lead.zip],
    ["Service", lead.service], ["Details", lead.message || "-"], ["Consent", "Yes (TCPA checkbox ticked)"],
    ["Submitted", when], ["Page", page], ["IP", ip],
  ];
  const html = `<h2>New HVAC service request</h2><table cellpadding="6">${rows
    .map(([k, v]) => `<tr><td><b>${esc(k)}</b></td><td>${esc(String(v))}</td></tr>`).join("")}</table>`;

  const r = await fetch("https://api.resend.com/emails", {
    method: "POST",
    headers: { Authorization: `Bearer ${env.RESEND_API_KEY}`, "Content-Type": "application/json" },
    body: JSON.stringify({
      from: env.LEAD_FROM_EMAIL,
      to: [env.LEAD_TO_EMAIL],
      reply_to: lead.email || undefined,
      subject: `HVAC request: ${lead.service} - ZIP ${lead.zip}`,
      html,
    }),
  });

  if (!r.ok) return json({ error: "Sorry, the request could not be sent. Please try again." }, 502);
  return json({ ok: true });
}

export const onRequest = () => json({ error: "Method not allowed." }, 405);
