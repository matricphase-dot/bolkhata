# Round 2 submission checklist — current status

**Deadline:** 30 Nov 2026, 11:59 pm UTC. The submission is one-time; do not submit until every link and file has been checked.

## Project and technical requirements

- [x] Public GitHub repository was verified earlier: https://github.com/matricphase-dot/bolkhata (latest externally checked main commit: `c04e2c7`).
- [x] Dockerfile and `docker-compose.yml` are present; Compose maps host port `3000` to container port `3000`.
- [x] The app starts without secrets or environment variables. `.env.example` is a note only.
- [x] `index.html` exceeds 300 lines. This confirms the line count only; it does not certify participant authorship.
- [x] Latest local `npm test` run passed: 14 parser tests and 4 JSDOM UI tests covering English, Hindi, Hinglish, Marathi, review/edit, explicit save, Hinglish/Marathi Q&A, voice fallback, and mute control.
- [x] Headless Chromium rendering of the current local files was checked at desktop and mobile widths; the four language modes were verified, with no horizontal overflow or page errors. Speech APIs were mocked for UI tests; this is not a real microphone or speaker test.
- [x] Marathi text has a bundled Noto Sans Devanagari font. English, Hindi, Hinglish (Roman-script Hindi), and Marathi each have language-specific examples and questions. Hinglish mic recognition requests `hi-IN`; parser and UI tests cover Hinglish entry, review, spoken reply, and khata Q&A. Marathi voice fallback remains disclosed.
- [x] Pitch deck `pitch-deck.pdf`: 5 pages, 15,264 bytes, text-readable, and visually reviewed. It covers problem/users, solution, dependencies/fallbacks, risk, and launch/pilot targets; the pilot numbers are clearly described as proposed, not measured.
- [ ] **Push the current local Marathi/Hinglish/font/test changes to the public GitHub repository.** The workspace folder is not a Git clone; the assistant cannot push. Use the updated package ZIP or copy these changes into your local clone, then verify the new GitHub Actions run and redeployed Vercel page.
- [ ] Ask someone with Docker to run `docker compose up --build` from the updated project and confirm the app and bundled font load on port 3000.

## Demo and live experience

- [x] English-narrated four-language walkthrough generated: `/home/user/bolkhata-demo/BolKhata-Four-Language-demo-English-voiceover.mp4`.
- [x] Video is 1280×720, H.264/AAC, 2:23, and uses fictional data. It shows English, Hindi, Hinglish, and Marathi examples; review-before-save, explicit confirmation, updated ledger, Marathi Q&A, and browser voice fallback. All sample entries are typed; it does not claim live microphone capture.
- [ ] Listen to the final MP4 from beginning to end before upload; the generated narration has not yet had a human audio-quality review.
- [ ] **Real-device check:** try Hinglish recognition (requested through Hindi `hi-IN`) and Marathi microphone recognition/spoken output in Chrome on the exact demo device. If the device has no Marathi speech voice, keep the visible-text/Hindi-fallback disclosure. Do not claim real microphone audio in the generated recording; it uses typed inputs and simulated browser speech states.
- [ ] Upload the final video to YouTube as **public or unlisted**, confirm it plays in an incognito window, and copy the URL. YouTube upload is not available from this workspace.
- [ ] Update the public Vercel link after the GitHub push; the existing public URL has not been verified against these latest local fixes.

## Final submission

- [ ] Add the verified YouTube URL and current public live-app URL (optional) to the form.
- [ ] Upload the visually checked PDF and verify the repository/video links open without login.
- [ ] Describe AI assistance and actual testing honestly; do not claim interviews, pilot outcomes, measured accuracy, or full Marathi speech support beyond what was actually verified.
- [ ] Re-read the one-time submission and submit before the deadline. No submission has been made.
