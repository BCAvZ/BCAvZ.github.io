---
title: Fizzarium – directing AI agents to ship a game
---

# Fizzarium: directing AI agents to ship a game

**Fizzarium** is a cosy incremental game: plant seeds, kick fruit into a hungry goldfish's mouth (trick shots off the glass pay extra), buy upgrades at night, and grow the fish until it outgrows its bowl. Made with Godot 4 for Android, PC and the web.

I built it as the **producer, designer and reviewer** of a team of AI coding agents (Claude). The agents wrote the code. My job was the one a game director has: set the vision, split it into work, make the calls, playtest, and say "not good enough yet".

[Play it in your browser](/Fizzarium/play/) (also on [itch.io](https://izzyproductions.itch.io/fizzarium)) · [My playbook for working this way](playbook/)

<video src="media/trailer.mp4" poster="media/trailer-poster.jpg" controls muted playsinline preload="none" style="width:100%;max-width:960px;border-radius:8px"></video>

*Trailer, rendered by a script from scripted in-game shots (no screen recording, no editing by hand). It opens on a calm planting moment, builds from a single trick shot to a triple, and ends on one kick that bounces off a toy, clips a seagull and splashes into the fish's mouth.*

## From day 1 to now

| Day 1 | Now |
| --- | --- |
| ![The first build: flat 2D fishbowl](media/early-day1-bowl.jpg) | ![Current beach tank](media/now-beach.jpg) |
| ![First trick shot](media/early-trickshot.jpg) | ![Current trick shot](media/now-trick.jpg) |
| ![First night shop: three buttons](media/early-shop.jpg) | ![Current night skill web](media/now-shop.jpg) |
| ![First pond](media/early-pond.jpg) | ![Current pond](media/now-pond.jpg) |

The first playable build (left) was a placeholder 2D prototype to test the core loop: is kicking fruit into a fish fun? Once the answer was yes, I chose to rework it into 2.5D. The first 3D pass looked like this:

![First 3D pass: four screenshots of the reworked tank](media/mid-3d-first-pass.jpg)

Everything after that was iteration: playtest on my phone, write down what felt off, send it back.

![Pond zoom: before and after](media/iter-pond-zoom.jpg)
*One iteration: the pond felt cramped, so the camera pulls back and everything but the fish gets smaller.*

![The tuxedo cat smacks the bowl into the pond](media/story-cat-smack.gif)
*Late in the project I added a story: a tuxedo cat villain who knocks the bowl into the pond. Described in one paragraph, built and tuned in a day.*

## What this shows

This is not "type one prompt, get a game". One prompt gets you a demo. Shipping takes the same things it takes with a human team.

**1. Running a team, not a chat.** I ran one coordinator and a separate agent thread for each goal (a feature, a bug, a research question), many in parallel. Overnight I would start 8 idea threads (level design, clarity, features, monetization, performance, marketing, audio and accessibility, UI). Each came back with a ranked ideas doc, and the standout low-risk picks already built as small pull requests. I reviewed them all in the morning and approved in one line.

**2. Decisions and scope.** The agents propose, I decide. Android first, PC later. Three worlds, about two hours of play. No second fish. Keep the third world secret in the trailer. Performance work waits until the feature work is finished, so we don't optimise code that is still changing. Clarity and quality of life come first, because it's a cosy game.

**3. Playtest-driven iteration.** Every pull request builds an Android APK, Windows, Linux and web build in CI. I played them on my phone and sent batched feedback ("the night is too dark", "the MEGA bonus comes too early in the trailer, build up to it"). Each round produced a new build to play.

**4. Proof, not promises.** I judged results, not code. Every change came with screenshots or GIFs from the game running headless. The agents wrote 50+ scripted test scenes, so a change could be checked and shown without me. The trailer itself is a script: one click re-shoots every scene after an art change.

**5. Standing rules and memory.** Rules I'd otherwise repeat go into shared project memory once: short replies, one pull request per item, merge once CI is green, one-line "why" for technical choices. Every new agent starts from those, plus one notes file per topic (release setup, marketing plan, UI style) holding the decisions and their dates.

**6. Licensing and safety hygiene.** Only CC0 or credit-only assets, never AI-generated art. Every asset gets a credits row in the same commit it's added. The code is under a proprietary licence in a private repo. Signing keys and API tokens never go into chats, docs or memory; I add them myself in the service's settings.

## In numbers

- **~4 days** from first commit to a three-world game with story, trailer and store builds
- **100+ merged pull requests**, each small, reviewed by result and CI-checked
- **~12,500 lines** of GDScript, **50+** scripted test and capture scenes
- **4 platforms** built on every change: Android, Windows, Linux, web

## Want to work this way?

I wrote down the patterns as a short, reusable [playbook](playbook/): one thread per goal, standing rules in memory, overnight idea batches, decision cards, CI-green-means-merge, and the steps a human should keep for themselves.

---

<small>Fizzarium © Izzy Productions, all rights reserved. Art: Kenney (CC0). Font: Fredoka (OFL). Trailer music: "Sicilian Sun" by Konrad "FeniX" Gadzina ([CC-BY 3.0](https://opengameart.org/content/sicilian-sun)) and "Relaxed Village" by jocolloman ([CC-BY 4.0](https://opengameart.org/content/relaxed-village)).</small>
