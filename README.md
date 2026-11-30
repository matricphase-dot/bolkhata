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

1. Open the HTTPS link in Chrome on the demo device, allow microphone access, and choose **English**, **Hindi**, **Hinglish** (Roman-script Hindi), or **Marathi** under **Voice**. Sample phrases and question prompts switch with the selected mode; the main screen controls remain in English. Web speech support varies by browser, so test the exact device before recording.

The header date and daily summary follow the device’s local calendar. They refresh on returning to the tab and at least once per minute, so the displayed day rolls over without a manual reload.
2. Try an English phrase: **“Rafiq owes ₹250, remind me Friday.”** For Hinglish, try **“Rahul ko paanch sau rupaye udhaar diya, Friday ko yaad dilana.”** The Hindi example is **“राहुल को पाँच सौ रुपये उधार, शुक्रवार को याद दिलाना,”** and Marathi is **“राहुलला पाचशे रुपये उधारी दिली, शुक्रवारी आठवण करून द्या.”** The typed path is available if speech recognition is unsupported.
3. Click **Review entry**. BolKhata attempts a spoken read-back of the type, customer, amount, and reminder; edit any field that needs correction. Nothing has been saved yet. If speech is unavailable, the draft remains editable and visible.
4. Click **Confirm & save**. BolKhata records the entry locally and attempts a spoken confirmation when a suitable browser voice is available.
5. Switch **Voice** to Marathi, then in **Ask your khata** ask **“कोणाची उधारी बाकी आहे?”** BolKhata answers in Marathi from the saved ledger. Use the small microphone where supported, or type the question; answers stay visible either way.
6. Use **Voice replies on/off** to control spoken responses. If speech recognition is unavailable, use the typed fallback.

The initial shop and entries are fictional. Use a fictional customer for demos; do not enter sensitive or real financial information.

## Voice, storage, and limitations

- Voice capture uses the browser's Web Speech recognition implementation when available. Spoken read-backs use browser speech synthesis; no AI or speech API key is required. Hinglish capture requests the browser's Hindi (`hi-IN`) recognition engine, which may return either Roman or Devanagari text depending on the device; the typed Roman-script fallback is available.
- Hinglish read-backs use an installed Hindi voice where available, then try an English voice; the status message explains a fallback and the answer remains visible if speech is unavailable. For Marathi, the app selects an installed Marathi (`mr-IN`) voice when present, otherwise clearly reports and tries an available Hindi voice. These voice fallbacks are browser/device-dependent and still need a real-device check.
- The app has typed fallbacks for entries and questions. Chrome is the recommended recording browser because some Edge configurations can start recognition but return no transcript. Test both capture and spoken replies on the exact demo device before recording.
- Transaction parsing is a small, transparent client-side prototype parser; it is not an accounting engine or an AI model. The confirmation step is mandatory before saving.
- Confirmed ledger entries are stored in this browser's `localStorage`. They are not synced or backed up; clearing browser data removes them. Browser speech transcription may be handled by the browser's speech service, so use fictional demo data.
- The interface uses no external images, font CDNs, API keys, or backend services. A small Noto Sans Devanagari font is bundled locally for Hindi/Marathi text (SIL Open Font License; notice in `assets/fonts/OFL.txt`).

## Optional Vercel live link

This is also a static site, so Vercel can serve the same `index.html` over HTTPS without Docker or environment variables. Import the public GitHub repository, set **Framework Preset** to **Other**, leave the **Build Command** blank, and use the repository root as the output directory. No API keys are needed. The Vercel URL is separate from the Docker test: still verify `docker compose up --build` independently for the submission.

After deployment, open the direct HTTPS URL in Chrome, allow microphone access, and test both the mic and browser spoken replies. Speech recognition support depends on the browser and its speech service; use the typed fallback if unsupported, but record the demo on a device where the voice interaction works.

## Tests

Run the parser and simulated UI smoke tests with Node.js:

```bash
npm ci
npm test
```

The parser suite exercises English, Hindi, Hinglish, and Marathi phrases. The UI suite simulates browser speech APIs and checks all four modes, Hinglish entry/read-back and khata questions, Marathi capture/review/edit/explicit save and Q&A, voice fallback, and the mute control. These are automated simulations, not a real microphone, network speech-service, or speaker test. GitHub Actions also builds the container and checks port 3000 after each push/PR.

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
