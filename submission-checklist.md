# Round 2 submission checklist

The dashboard says the submission is a one-time submit. Do not submit until all links/files are checked.

## Code / GitHub
- [x] App has no secret keys or backend requirement.
- [x] `Dockerfile` and `docker-compose.yml` included; Compose maps host port 3000 to container port 3000.
- [x] `.env.example` included as a note; no environment variables are read.
- [ ] Check that the GitHub Actions Docker smoke test passes after upload.
- [ ] If available, ask a friend with Docker to run `docker compose up --build` on a clean machine.
- [ ] Verify `http://localhost:3000` shows BolKhata, not an Nginx default page.
- [ ] Test the microphone in the exact browser/device used for the demo.
- [ ] Create a public GitHub repository and upload this project. Verify the README and compose file are visible.
- [ ] Ask another person to clone/download and run it.

## Demo video
- [ ] Record the actual prototype interaction using fictional data.
- [ ] Show speak -> review -> confirm -> retrieve balance.
- [ ] Keep the final YouTube video public or unlisted and <= 3 minutes.
- [ ] Add the YouTube URL to the submission form.

## Pitch deck
- [x] Text-first PDF draft created with problem, users/scale reference, dependencies/fallbacks, and launch plan.
- [ ] Review the market-size proxy and source; do not label it as TAM.
- [ ] Confirm all pilot numbers are targets, not claimed results.
- [ ] Upload the final PDF.

## Process honesty
- [ ] Use Wispr Flow for the voice work you actually perform during this build.
- [ ] Describe only real Flow usage, user interviews, tests, partnerships, and results.
- [ ] Keep real customer names/financial entries out of the demo and public repository.

## Optional live link
- [ ] Deploy only if time allows and test it from a logged-out browser. The link is optional and self-hosted.
