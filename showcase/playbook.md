---
title: Claude projects playbook
---

# Claude projects playbook

Treat a Claude project like a small studio: one coordinator you talk to, one thread per goal doing the work, and a shared memory that holds your standing rules. You drop a request, walk away, and come back to finished work, pull requests and short summaries. These patterns come from building a small game end to end, but they work for any project with a repo or a pile of documents.

## 1. Structure: one chat, one thread per goal

Talk to the coordinator in the project chat; it starts a thread for each goal and reports back.

- **One thread = one goal.** "Add a settings menu", "Research pricing", "Fix the Safari bug". Small, nameable goals keep each thread's context clean and its title findable.
- **Feedback on work goes in that work's thread.** The thread already knows the code and the decisions, so it fixes things fastest.
- **New features go through the coordinator.** It decides whether it is a new thread or fits an existing one, and keeps the big picture.
- **Let threads run in parallel**, but tell the coordinator which ones touch the same files so it can stagger them.
- **Resolve threads when done.** Open threads are your to-do list; a clean list is easy to skim.

## 2. Standing rules live in project memory

Anything you would otherwise repeat to every new thread belongs in memory. Say "remember this" once and every later thread follows it.

- **Preferences:** language, reply length, "explain the why briefly", "challenge my ideas".
- **Process rules:** "merge PRs yourself once CI is green", "one PR per item", "screenshots before merge".
- **Hard constraints:** asset licences allowed (for example CC0 or credit-only, never AI art), target platforms, budget.
- **One file per topic, plus a short index.** For example release setup, marketing plan, UI style. Each file holds the doc link, decisions made, and current status, so a fresh thread is up to speed in seconds.
- **Decisions get dated.** "Picked option B on 5 Dec" stops threads from re-asking settled questions.

## 3. The overnight ideas batch

Before bed, ask for several parallel "ideas" threads, one per angle. Wake up to a stack of reviewed options instead of a blank page.

1. **Pick 5 to 8 angles.** For a game: level design, clarity and onboarding, new features, monetization, performance, trailer and marketing, audio and accessibility, UI.
2. **Each thread ends in an ideas doc** with ranked picks, effort, risk and a recommendation.
3. **Allow low-risk wins.** Each thread may build its one or two standout, low-risk picks as small PRs, so some ideas are already playable by morning.
4. **One morning roundup.** The coordinator gives a single message with every doc link and the top picks, not eight separate pings.
5. **Approve in one line.** "Agree with the clarity doc, go for it" turns a whole doc into work.

## 4. Decisions, approvals and sequencing

- **Decision cards for real choices.** Let Claude ask with a multiple-choice card and a recommendation; tap an option instead of typing. Reversible steps it just does and tells you.
- **Approve big batches in one line.** Approving a doc approves everything in it, so threads don't come back per item.
- **Set an order when work collides.** For example: "performance work waits until the other threads finish, and starts only after the features thread signs off." Optimising code that is still changing wastes effort.
- **Name your priorities.** "Clarity and quality of life come first for a cosy game" lets threads make good calls without you.
- **Ask for R&D effort explicitly when quality matters.** "Research how good games do this, try a few versions, show me before and after" gets a better result than "make it nicer".

## 5. Code and PR habits

- **One PR per item.** Small PRs merge cleanly when several threads share the main branch, and are easy to undo.
- **CI green means merge.** Give a standing rule that threads merge their own PRs once checks pass, so work never waits on you.
- **Visual proof in every PR.** Claude can run the app headless and take screenshots or GIFs. Ask for before/after pictures so you can review from your phone.
- **Build a capture tool once, reuse it.** A scripted screenshot or trailer-capture tool, re-run by GitHub Actions, gives fresh footage after every change.
- **CI artifacts are deliverables.** Have CI produce the installable build (for example an Android APK) or trailer clips per PR; you download and test, nobody builds locally.
- **Playtest, then batch feedback.** Play a build, write all notes in one message to the thread that made it.

## 6. Steps only you can do

Some things Claude can't or shouldn't touch: repo secrets, store accounts, payments, signing keys, repo settings. Ask for them as short click-paths, for example *Repo → Settings → Secrets and variables → Actions → New secret*, with the exact name to paste. Claude keeps working on everything that doesn't depend on it, and keeps secrets out of docs, chats and memory.

## 7. Copy these prompts

**Kick-off**
> Remember for this project: English, short replies, a one-line "why" for technical choices, and challenge my ideas. Merge your own PRs once CI is green. One PR per item. Only CC0 or credit-only assets, never AI art.

**Overnight ideas batch**
> Tonight, start one ideas thread each for: level design, clarity, new features, monetization, performance, trailer/marketing, audio and accessibility, UI. Each ends in an ideas doc with ranked picks. Build standout low-risk picks as small PRs. Give me one roundup with all doc links in the morning.

**Approving**
> Agree with the clarity doc and the level design doc, go for it.

**Sequencing**
> Performance work starts only after the other threads finish and the features thread signs off.

**Quality push**
> Put real R&D effort in: look at how great games do this, try a few versions, and show me before/after GIFs.

**Feedback in a thread**
> Played the build. Kick feels great, but the night is too dark and the shop button is hard to find.

**Human step**
> Give me the exact click-path for anything you need me to do in settings or accounts.

**Reuse**
> Write a short playbook of how we used Claude in this project so I can reuse it.

## 8. Pitfalls to avoid

- **Giant threads.** A thread that does ten things loses focus; split by goal.
- **Rules said only in chat.** If it isn't in memory, the next thread won't know it.
- **Parallel threads editing the same files.** Stagger them or keep PRs tiny.
- **Reviewing code instead of results.** Ask for screenshots, GIFs and builds; judge what you see and play.
- **Secrets in chat or docs.** Paste them only into the service's own settings page.
