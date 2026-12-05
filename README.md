# ComfortRoute — comfortroute.us

Nationwide HVAC services website (static, Cloudflare Pages).

- Progress: [`STATUS.md`](STATUS.md). Full step log: [`RECORD-REGISTER.md`](RECORD-REGISTER.md)
- Research: [`research/`](research/)
- Source: [`src/`](src/). Built output: [`site/`](site/)

## Build

```bash
pip install pillow        # only dependency (image sizes)
python3 src/build.py      # writes site/
python3 src/audit.py      # self-audit, must show 0 failed
```

## Deploy on Cloudflare Pages

1. Connect this GitHub repo in Cloudflare Pages.
2. Build command: *(none)*. Build output directory: `site`. Functions are picked up from `/functions`.
3. Environment variables (Production):
   - `RESEND_API_KEY`: Resend API key (secret)
   - `LEAD_TO_EMAIL`: inbox for service requests
   - `LEAD_FROM_EMAIL`: verified sender, e.g. `ComfortRoute <leads@comfortroute.us>`
4. Add the custom domain `comfortroute.us`, then turn on Cloudflare Web Analytics.

## Phone number

Set `phone_display` (e.g. `(800) 555-0100`) and `phone_e164` (e.g. `+18005550100`) in `src/data/site.json`, then rebuild. Every call button, the header, the footer, the mobile bar and the schema update together.
