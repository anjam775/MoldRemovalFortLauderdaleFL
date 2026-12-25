# Lauderdale Mold Pros: Status

**Last updated:** 2026-12-24
**Full log:** RECORD-REGISTER.md · **Plan:** PLAN.md

| | Step | State |
|---|---|---|
| Previous | Step 3: Build 2, five more service pages (9 in total) | Done, pushed |
| Current | Step 4: Build 3, locations hub and five area pages | Done, audit 0 issues |
| Next | Step 5: Build 4, blog hub, first posts and glossary | Ready to start |
| Coming | Launch: domain, phone, form email, Cloudflare Pages | Planned |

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
- Buy moldremovalfortlauderdalefl.us at launch, after Build 4 (owner's plan).
- Real phone number to replace (800) 555-0199. Do not launch with the placeholder.
- After the site is live: submit it to LeadSmart for review, and ask what counts as a paid mold call.
- Confirm the call flow announces recording at the start. Florida needs everyone's consent.
- Have a Florida lawyer confirm the referral wording is enough under the mold licensing law (Fla. Stat. § 468.8419).
- Photos: pages use drawn diagrams so far. Attach photos if you want them added.
