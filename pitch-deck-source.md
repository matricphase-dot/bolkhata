# BolKhata — Round 2 pitch deck source

This is the editable source for `pitch-deck.pdf`. The cover QR and clickable QR area open the public live prototype: https://bolkhata-dusky.vercel.app/. The phone-first launch and QR-speaker expansion below are a **proposed roadmap**. Seller interviews, a production mobile app, payment integration, hardware, partnerships, pricing, and pilot outcomes are not yet claimed as completed or secured.

## 1. BolKhata

A voice-first daily khata for street vendors and tiny shops. Theme: Livelihoods and small business. Core loop: speak, review, confirm, recall. The prototype demonstrates English, Hindi, Hinglish (Roman-script Hindi), and Marathi modes.

## 2. Problem and first users

Street vendors and tiny shops handle daily cash sales and customer credit (udhaar). While serving a queue, stopping to fill a phone form may add friction. A handwritten credit note can also be difficult to search later. This is a working hypothesis to validate, not a completed user-research finding.

First users: owner-operators of street stalls or tiny shops who regularly let repeat customers pay later. First pilot target: 5–10 sellers in one Mumbai neighborhood. That is a test target, not a count of users already reached.

Scale reference, not TAM: PIB reported that nearly 63 lakh street vendors had benefited from PM-SVANidhi by March 2024. Source: https://www.pib.gov.in/Pressreleaseshare.aspx?PRID=1963799

## 3. Product flow

A seller can say, “Rahul ko paanch sau rupaye udhaar diya, Friday ko yaad dilana.” BolKhata proposes the transaction type, customer, amount, and reminder date. The seller reviews and edits the draft; only explicit confirmation saves it. The ledger can then answer a question such as, “Kis ka udhaar baaki hai?” The prototype includes English, Hindi, Hinglish, and Marathi examples, with typing available if browser speech is unavailable.

The current prototype stores sample ledger entries locally. It does not process UPI or other payments, confirm bank settlement, collect debt, or provide financial advice. Any future payment QR or soundbox integration is a separate, unbuilt roadmap item.

## 4. Dependencies, trust, and boundaries

The current prototype is static HTML, CSS, and JavaScript served with Nginx in Docker Compose. It needs no backend, environment variables, secret keys, or paid API to open. Voice capture uses browser speech recognition; Hinglish capture requests the Hindi (`hi-IN`) recognition engine and may return Roman or Devanagari text depending on the device. Spoken replies use browser speech synthesis, with disclosed Marathi/Hinglish voice fallbacks. Browser, language, accent, microphone permission, installed voices, and network support can vary.

If speech recognition fails, entries and questions can be typed and answers remain visible. Data uses browser `localStorage` only: there is no sync or backup, and clearing browser data removes entries. Browser transcription may use its own network speech service, so demos use fictional data. A misheard name, amount, or date can damage trust; read-back, editable review, explicit confirmation, and correction are essential. A production service would need consent, security, reliable backup/sync, deletion controls, and appropriate privacy and legal review.

## 5. Proposed launch roadmap: phone first, soundbox later

**Phase 0 — Discover and validate the workflow.** Speak with 5–10 Mumbai sellers about current udhaar records, languages, privacy expectations, payment habits, and missed entries. Observe real tasks with consent. This research is planned, not completed. Continue only if sellers are willing to test the workflow.

**Phase 1 — Android-first phone app or installable PWA.** Use the seller’s existing phone microphone and speaker; keep typed fallback, read-back, editable review, and explicit save. Begin with a small, local-first ledger pilot for 5–10 sellers in one market. Keep customer payments in their existing UPI/payment app or bank-provided QR; the BolKhata prototype does not process or verify payments. Validate usability, language support, privacy expectations, and willingness to pay before spending on hardware.

**Phase 2 — Optional QR-speaker device after evidence.** If sellers repeatedly use the phone product and request a louder or hands-free device, prototype a paired soundbox. The phone app remains usable without it. Keep the customer’s payment QR distinct from the device’s setup/pairing QR. Only announce an incoming payment after a trusted provider confirms settlement; never rely on a screenshot or customer assertion. This requires a suitable payment partner, technical integration, security/legal review, hardware cost and repair estimates, and user consent. No partner, device, or integration is currently secured.

## 6. Business model, go-to-market, and scale gates

**Acquisition and onboarding hypothesis:** Start with founder-led demos in one Mumbai market; invite vendors through local market groups, vendor associations, and seller referrals. Demonstrate setup in the languages sellers use; offer short onboarding and practical support. Expand one market at a time only if sellers return to the tool.

**Revenue hypotheses, not prices or commitments:** Test a free basic ledger against a low-cost subscription for optional secure backup, multi-device access, reminders, or staff access. If a speaker is useful and affordable, test sale or rental only after reliability, repair, connectivity, and unit costs are known. Do not assume payment-processing revenue; any future payment feature must use an appropriate partner and legal/compliance review. Initial costs to validate include app development, field onboarding/support, secure hosting/sync, localization, and—only in a later phase—hardware, connectivity, servicing, and replacements.

**Proposed pilot signals, not measured results:** At least 8 of 10 test phrases interpreted with the correct transaction details on the first pass; at least 4 of 5 sellers retrieve a balance without help in under 30 seconds. Also track setup success, edits/corrections, weekly repeat use, retention, privacy concerns, willingness to pay, and (only for a later soundbox pilot) verified payment-alert accuracy, device uptime, and repair needs. If targets miss, fix the workflow and retest before expansion or hardware spend.

**Trust guardrails:** Keep payment and device-pairing QR functions distinct. The app does not hold funds. Do not announce payment as received without a verified provider event. Clearly explain local storage, future sync, consent, and how sellers can correct or remove their data.
