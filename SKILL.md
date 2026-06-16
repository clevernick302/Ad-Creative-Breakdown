---
name: ad-creative-breakdown
description: Analyze ecommerce ad creatives, UGC videos, static ads, landing-page hero sections, ad scripts, creator briefs, competitor ads, video ad files, or performance snapshots. Use when the user asks to break down ads, analyze ad creative, transcribe a video ad, extract key frames, find hooks/selling points, improve TikTok/Meta/Google/Shopify creatives, turn ads into reusable testing variables, audit UGC, compare creatives, or build a creative testing plan.
---

# Ad Creative Breakdown

## Overview

Use this skill to turn an ad creative into a reusable growth artifact: what it promises, why it should be believed, who it targets, where it may fail, and which variables are worth testing next.

Prefer practical marketing judgment over generic praise. The output should help a media buyer, creative strategist, ecommerce operator, or founder decide what to keep, cut, remake, test, or route back to the product page.

## Intake

Accept any of these inputs:

- Video, image, screenshot, storyboard, script, transcript, URL, ad-library copy, creator brief, landing-page hero, product page module, or campaign metric snapshot.
- If the asset is visual and available locally, inspect it directly. If it is a URL and browsing is needed, fetch the page or ask for access only when blocked.
- If performance data is provided, combine creative diagnosis with metric interpretation. If no performance data is provided, mark judgments as hypotheses.

When the user gives multiple creatives, compare them on the same dimensions and identify transferable patterns rather than ranking by taste.

## Workflow

1. Identify the asset type, platform context, product category, funnel stage, and likely audience.
2. Extract the creative skeleton: hook, problem, product reveal, proof, offer, objection handling, CTA, pacing, and format.
3. Separate claims from evidence. Flag unsupported, risky, vague, or overpromised claims.
4. Diagnose the conversion path: what the ad makes the user expect, what the landing page or checkout must confirm, and what may cause drop-off.
5. Translate the creative into testable variables: hook angle, opening visual, proof type, persona, offer framing, CTA, duration, format, creator style, and page-matching requirement.
6. Produce a clear action list: keep, remake, cut, test, request missing evidence, route to page/customer-service/product/fulfillment.

For deeper scoring rubrics, output templates, and ecommerce-specific examples, read `references/breakdown-framework.md`.

## Video Preprocessing

When the user provides a local video file, preprocess it before strategic analysis whenever possible:

1. Run `scripts/video_preprocess.py <video-path> --output <analysis-folder>` to extract audio, key frames, metadata, and a review notes file.
2. Use `--transcribe auto` by default. The script tries `faster_whisper` first, then `whisper`. Successful transcription is written to `transcript.md` with timestamps.
3. Keep frame extraction focused. The default is 5 key-position frames, not a large contact sheet: opening, early hook, middle/product use, late proof or offer, and closing CTA.
4. Inspect the extracted frames directly when visual judgment matters. Focus especially on the first frame, first product reveal, proof moment, offer/CTA frame, and final frame.
5. Combine the transcript and frames into a timeline: what is said, what is shown, and what conversion job each moment performs.

### Transcript Notes

- `faster-whisper` is the preferred transcription engine. If the model is not cached yet, the first run may need network access to download the model.
- The script sets model/cache paths inside this skill at `cache/` so it does not depend on user-profile cache permissions.
- Treat transcript text as the source for spoken claims, product naming, hook timing, and CTA timing. Treat frames as the source for visual proof, product visibility, and message-match issues.
- If `transcript_status` is `unavailable`, continue with key-frame analysis but clearly state that spoken claims were not fully verified.
- If the user provides both a transcript and a video, compare them. Flag any mismatch between voiceover, captions, and visuals.

If `ffmpeg` or `ffprobe` is unavailable, tell the user that video extraction could not run in the current environment and ask for a transcript, screenshots, or permission to install/provide the missing dependency.

## Output Shape

Default to Chinese when the user writes in Chinese. Keep the answer structured and specific.

Use this order unless the user asks otherwise:

1. One-line verdict
2. Creative skeleton
3. What works
4. Weak spots and risks
5. Reusable variables
6. Next tests
7. Landing-page or operations handoff

Avoid vague comments such as "make it more engaging" or "improve visuals." Replace them with concrete rewrites, shots, hooks, claims, proof assets, or test cells.

## Evidence Discipline

- Distinguish observed facts from inferred intent.
- Do not invent performance data, product facts, regulations, or platform policy.
- If a claim involves health, finance, safety, warranties, delivery time, discounts, compatibility, or regulated outcomes, recommend evidence review and safer wording.
- If the ad relies on creator/UGC endorsement, check whether disclosure, usage rights, music rights, edit rights, and whitelisting rights are mentioned.

## Common Deliverables

- Single creative teardown
- Competitor ad teardown
- UGC script rewrite
- Video transcript and key-frame extraction
- Hook bank from one winning creative
- Creative testing matrix
- Static ad or first-screen audit
- Ad-to-landing-page message match audit
- Weekly creative review notes
