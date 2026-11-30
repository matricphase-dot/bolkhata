# BolKhata — Round 1 working draft

Use these as drafts, not claims about research already done. Review the wording, then dictate or refine your final submission in Wispr Flow as the hackathon requires.

## Activity 01 — Idea

**BolKhata is a voice-first daily ledger for India’s street vendors and tiny shops that track small sales and customer credit while serving customers.** A seller can say, in natural Hindi, Marathi, Hinglish, or English, “Rafiq ko ₹250 udhaar; Friday ko yaad dilana.” BolKhata repeats the customer, amount, and reminder date for confirmation, saves the entry, and answers questions such as “Aaj kitni bikri hui?” or “Kiska udhaar baaki hai?” Keeping up with a notebook or entering every transaction into a form can interrupt a busy workday. Speaking is a quicker, hands-free way to capture and retrieve a small transaction, especially for someone less comfortable typing on a phone. The goal is to make everyday sales and udhaar easier to remember and follow up.

## Activity 02 — Prompt for an AI app builder

> Build a working, mobile-first web prototype called **BolKhata**, a voice-first khata for street vendors and tiny shops in India. The core flow must be simple: a seller speaks or types a natural phrase, reviews the app’s interpretation, edits it if needed, and confirms before anything is saved.
>
> Include a language selector for English (India), Hindi, and Marathi voice input using browser speech recognition where available, plus an always-visible typed-input fallback. Parse a phrase into an entry type (sale, udhaar/credit given, or payment received), amount in rupees, customer when relevant, an optional reminder date, and a short note. If the amount or customer is unclear or missing, ask the user to fix it; never silently guess or save an unconfirmed entry.
>
> After confirmation, update a simple ledger and dashboard with today’s sales, outstanding udhaar by customer, and due/overdue reminders. Let the seller ask questions such as “How much did I sell today?”, “Who still owes me money?”, and “What is due today?” Show the answer clearly and offer read-aloud when supported.
>
> Make the prototype self-contained: use fictional sample data, persist demo entries in the browser’s local storage, and include a reset-demo control. Do not require sign-in, a backend, paid services, or external APIs. Clearly label sample data as fictional and explain that entries stay in the current browser. Use Indian rupee formatting, large touch targets, high-contrast readable text, accessible labels, responsive layouts, and a warm, trustworthy visual style. Do not use external images or fonts.
>
> **Demo phrases to support:** “Rafiq ko ₹250 udhaar, Friday ko yaad dilana”; “Aaj ₹1,200 ki bikri hui”; “Meena ne ₹300 de diye.” The user must be able to correct the parsed result before saving.

## Activity 03 — Impact (prepare for when it opens)

If BolKhata works, small sellers who regularly extend customer credit could capture those entries at the moment they happen, see who owes what, and spend less time searching through notes or relying on memory. The intended change is better recall and easier follow-up—not a promise of higher income or recovered debt.

I would evaluate the prototype by observing whether sellers can record a sale or udhaar accurately, correct a misunderstanding before saving, and retrieve a balance or reminder without help. Useful measures are transaction-entry time, the share of test phrases interpreted correctly after user confirmation, success on “who owes me?”/“what is due?” tasks, and whether a seller says the flow fits their real routine. These would be test results to collect, not assumed outcomes.

## Prototype notes

- **Target user:** a small cash-and-credit seller, starting with a street vendor or tiny shop.
- **Core promise:** speak → review → confirm → recall.
- **Why voice:** quick hands-free capture while serving customers; fewer taps and form fields.
- **Trust feature:** the seller sees the customer, amount, and date before saving.
- **Research check before claiming impact:** ask one or two local sellers how they currently track sales and udhaar, what goes wrong, and what they would trust a phone to remember. Do not present fictional sample data as user research.
