# BolKhata — Round 2 pitch deck source

This text is the editable source for `pitch-deck.pdf`. Pilot metrics are proposed targets, not completed research or results.

## 1. BolKhata

A voice-first daily khata for street vendors and tiny shops. Theme: Livelihoods and small business. Core flow: speak, review, confirm, recall.

## 2. Problem and users

Street vendors and tiny shops handle daily cash sales and customer credit (udhaar). While serving a queue, stopping to fill a phone form adds friction. A handwritten credit note can also be difficult to search later. This is a working hypothesis to validate, not a completed user-research finding.

First users: owner-operators of street stalls or tiny shops who regularly let repeat customers pay later. First pilot target: 5–10 sellers in one Mumbai neighborhood. That is a test target, not a count of users already reached.

Scale reference, not TAM: PIB reported that nearly 63 lakh street vendors had benefited from PM-SVANidhi by March 2024. Source: https://www.pib.gov.in/Pressreleaseshare.aspx?PRID=1963799

## 3. Product flow

A seller says, “Rafiq ko paanch sau rupaye udhaar, Friday ko yaad dilana.” BolKhata reads back the captured phrase, proposes an entry type, customer, amount, and reminder date, and speaks the proposed details. The seller reviews and edits them. Only after confirmation does the app save to the local ledger and speak a short receipt. The seller can ask, “Who still owes me money?” by voice or text and hear or read the answer.

The product does not silently save unclear entries. This prototype does not process payments, collect debt, or provide financial advice.

## 4. Dependencies and failure plan

The app is static HTML, CSS, and JavaScript served with Nginx in Docker Compose. It needs no backend, environment variables, secret keys, or paid API to open. Voice capture uses browser Web Speech recognition, and spoken replies use built-in browser speech synthesis; browser, language, accent, microphone permission, available voices, and network support can vary. If speech recognition fails, entries and questions can be typed and answers remain visible. Transaction data uses browser localStorage only: there is no sync or backup, and clearing browser data removes demo entries. The browser speech service may process audio through its own network service, so the demo uses fictional data. The main risk is a misheard name, amount, or date; the mitigation is spoken read-back, editable review, explicit confirmation, and easy correction.

## 5. Launch plan and measures

Start by speaking with 5–10 sellers in one Mumbai neighborhood about how they record udhaar, what phrases and languages they use, and what they would trust a phone to remember. Then observe the core flow and measure real completion time and corrections. Proposed targets: at least 8 of 10 test phrases interpreted correctly on the first pass, and 4 of 5 sellers retrieving a balance without help in under 30 seconds. These are goals to test, not results already achieved. If the workflow proves useful, fix the most common errors and reach more sellers through local market groups or vendor associations, subject to permission and actual partner interest.
