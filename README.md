# BolKhata

**A voice-first khata prototype for street vendors and tiny shops.** Built for the *Livelihoods and small business* theme of Build for Bharat.

## Round 2 scope

One end-to-end flow: speak a customer-credit entry, hear the captured phrase, review and correct parsed details, confirm it, then ask who still owes money by voice or text and hear the answer. Spoken responses can be toggled on or off. This is a prototype, not a full accounting product.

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

## Try the voice-first flow

1. Open the HTTPS link in Chrome on the demo device, allow microphone access, and choose English, Hindi, or Marathi under **Voice**. Web speech support varies by browser; test the exact browser before recording.
2. Click the large microphone and say: **“Rafiq ko paanch sau rupaye udhaar, Friday ko yaad dilana.”** The app reads back the captured words.
3. Click **Review entry**. The app speaks the parsed type, customer, amount, and reminder; edit any field that needs correction. Nothing has been saved yet.
4. Click **Confirm & save**. BolKhata records it locally and speaks a confirmation.
5. In **Ask your khata**, click the small microphone and ask **“Who still owes me money?”** BolKhata answers from the saved ledger and reads the answer aloud. You can also type a question.
6. Use **Voice replies on/off** to control spoken responses. If speech recognition is unavailable, use the typed fallback.

The initial shop and entries are fictional. Use a fictional customer for demos; do not enter sensitive or real financial information.

## Voice, storage, and limitations

- Voice capture uses the browser's Web Speech recognition implementation when available. Spoken read-backs and answers use the browser's built-in speech synthesis; no AI or speech API key is required. Microphone permission, internet access, available browser voices, language, and accent performance can vary.
- The app has typed fallbacks for entries and questions. Chrome is the recommended recording browser because some Edge configurations can start recognition but return no transcript. Test both capture and spoken replies on the exact demo device before recording.
- Transaction parsing is a small, transparent client-side prototype parser; it is not an accounting engine or an AI model. The confirmation step is mandatory before saving.
- Confirmed ledger entries are stored in this browser's `localStorage`. They are not synced or backed up; clearing browser data removes them. Browser speech transcription may be handled by the browser's speech service, so use fictional demo data.
- There are no external images, fonts, API keys, or backend services.

## Optional Vercel live link

This is also a static site, so Vercel can serve the same `index.html` over HTTPS without Docker or environment variables. Import the public GitHub repository, set **Framework Preset** to **Other**, leave the **Build Command** blank, and use the repository root as the output directory. No API keys are needed. The Vercel URL is separate from the Docker test: still verify `docker compose up --build` independently for the submission.

After deployment, open the direct HTTPS URL in Chrome, allow microphone access, and test both the mic and browser spoken replies. Speech recognition support depends on the browser and its speech service; use the typed fallback if unsupported, but record the demo on a device where the voice interaction works.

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

- `index.html` — responsive interface, voice capture/read-back, spoken or typed khata questions, client-side parsing, and local ledger.
- `Dockerfile` and `docker-compose.yml` — one-command local run.
- `pitch-deck.pdf` — text-first pitch deck draft.
- `demo-script.md` — 3-minute recording plan.

## Build-process note

For an honest competition submission, record the actual Wispr Flow prompts, refinements, and tests used during your build. Do not claim a coding action was voice-driven unless you actually did it. Keep the public repository free of credentials and real customer data.
