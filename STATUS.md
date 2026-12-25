# Lauderdale Mold Pros: Status

**Last updated:** 2026-12-24
**Full log:** RECORD-REGISTER.md · **Plan:** PLAN.md

| | Step | State |
|---|---|---|
| Previous | Step 1: Niche, city, brand and domain check | Done |
| Current | Step 2: Build 1, website and legal pages | Done, audit 0 issues. Push waiting on a repo |
| Next | Step 3: Build 2, more service pages | Ready to start |
| Coming | Build 3 locations, Build 4 blog and glossary, launch | Planned |

## Working rules
- Update STATUS.md and RECORD-REGISTER.md after every step or build, then push all files to `main`.
- Follow the criteria docs and LeadSmart referral wording. No 24/7, license or years-in-business claims.
- Do not offer mold testing or inspection.
- Put external source links and internal links in the text, on the relevant words.
- Use Semrush through its website, not the connector.

## Build and deploy
- Build: `python3 _src/build.py` (writes `/public`). Audit: `python3 _src/audit.py`.
- Cloudflare Pages: no build command, output directory `public`. `functions/` runs the contact form.
- Form variables: RESEND_API_KEY (secret), LEAD_TO_EMAIL, LEAD_FROM_EMAIL.

## Open items (owner)
- Create an empty GitHub repo for this site.
- Buy moldremovalfortlauderdalefl.us.
- Real phone number to replace (800) 555-0199. Do not launch with the placeholder.
- Confirm LeadSmart routing, what counts as a paid mold call, and that they approve the wording.
- Confirm the call flow announces recording at the start. Florida needs everyone's consent.
- Confirm Anjam Javed as the owner named on the legal pages.
- Have a Florida lawyer confirm the referral wording is enough under the mold licensing law (Fla. Stat. § 468.8419).
- Photos: pages use drawn diagrams so far. Attach photos if you want them added.
