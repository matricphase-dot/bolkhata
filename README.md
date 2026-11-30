# BolKhata

**A voice-first khata prototype for street vendors and tiny shops.** Built for the *Livelihoods and small business* theme of Build for Bharat.

## Round 2 scope

One end-to-end flow: speak a customer-credit entry, review and correct the parsed details, confirm it, then see the outstanding balance and ask who still owes money. This is a prototype, not a full accounting product.

## Run with Docker Compose

Requires Docker Engine/Desktop with the Compose plugin.

```bash
docker compose up --build
```

Open **http://localhost:3000**. The app is served from the `bolkhata` service; port `3000` on your computer maps to port `3000` in the container. If host port 3000 is already in use, change the left side of the mapping (for example `3001:3000`) and open that host port.

Stop it with `Ctrl+C`, or from another terminal run:

```bash
docker compose down
```

No `.env` file, API key, database, or paid service is needed to start the main screen. There are no application environment variables in this prototype. The included `.env.example` is only a note; no values are read.

## Try the core flow

1. Use a recent version of Chrome or Edge, allow microphone access, and choose English, Hindi, or Marathi under **Voice**.
2. Click the microphone and say: **“Rafiq ko 500 rupaye udhaar, Friday ko yaad dilana.”**
3. If the browser cannot capture speech, enter the same phrase in the text box.
4. Review the proposed type, customer, amount, and due date. Correct anything the recognizer misunderstood.
5. Confirm and save. Check that the outstanding balance and reminder update.
6. Ask **“Who still owes me money?”** and verify the answer.

The initial shop and entries are fictional. Use a fictional customer for demos; do not enter sensitive or real financial information.

## Voice, storage, and limitations

- Voice capture uses the browser's Web Speech recognition implementation when available. It can require microphone permission, internet access, and a browser speech service; browser/language/accent performance varies.
- The app has a typed fallback. If speech recognition is unavailable, the core ledger can still be demonstrated using the fallback, but the voice interaction should be tested on the exact demo device before recording.
- Transaction parsing is a small, transparent client-side prototype parser; it is not an accounting engine or an AI model. The confirmation step is mandatory before saving.
- Confirmed ledger entries are stored in this browser's `localStorage`. They are not synced or backed up; clearing browser data removes them. Browser speech transcription may be handled by the browser's speech service, so use fictional demo data.
- There are no external images, fonts, API keys, or backend services.

## Optional Vercel live link

This is also a static site, so Vercel can serve the same `index.html` over HTTPS without Docker or environment variables. Import the public GitHub repository, set **Framework Preset** to **Other**, leave the **Build Command** blank, and use the repository root as the output directory. No API keys are needed. The Vercel URL is separate from the Docker test: still verify `docker compose up --build` independently for the submission.

After deployment, open the direct HTTPS URL in Chrome or Edge, allow microphone access, and test the core voice flow. Speech recognition support depends on the browser and its speech service; use the typed fallback if unsupported, but record the demo on a device where the voice interaction works.

## Tests

Run the parser smoke tests with Node.js:

```bash
node tests/parser-smoke.js
```

These check the actual parser functions embedded in `index.html` for the core sample phrases. The GitHub Actions workflow in `.github/workflows/docker-smoke.yml` also builds the container and verifies that port 3000 serves the app on each push/PR; it does not replace a real-browser microphone test.

## Demo acceptance checklist

- [ ] `docker compose up --build` starts without a `.env` file or secret key.
- [ ] `http://localhost:3000` shows the BolKhata app, not the Nginx welcome page.
- [ ] The microphone can capture a phrase in the browser used for the demo (or the fallback can be used when speech is unsupported).
- [ ] An udhaar entry can be reviewed, corrected, and confirmed.
- [ ] The balance/reminder and “who owes me?” response update from the saved entry.
- [ ] The demo uses fictional data and does not make unverified user-research claims.

## Repository contents

- `index.html` — responsive interface, client-side parsing, voice capture, local ledger, and demo queries.
- `Dockerfile` and `docker-compose.yml` — one-command local run.
- `pitch-deck.pdf` — text-first pitch deck draft.
- `demo-script.md` — 3-minute recording plan.

## Build-process note

For an honest competition submission, record the actual Wispr Flow prompts, refinements, and tests used during your build. Do not claim a coding action was voice-driven unless you actually did it. Keep the public repository free of credentials and real customer data.
