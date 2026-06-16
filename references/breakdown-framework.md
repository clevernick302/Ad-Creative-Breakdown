# Ad Creative Breakdown Framework

## Quick Scorecard

Score each area 1-5. Use short justifications.

| Area | What To Check |
|---|---|
| Hook clarity | Does the first 1-3 seconds name a problem, desire, identity, result, or curiosity gap? |
| Product understanding | Can a cold viewer quickly understand what the product is and when to use it? |
| Proof strength | Does the creative show results, demo, comparison, social proof, expert proof, or concrete detail? |
| Objection handling | Does it answer price, fit, size, compatibility, shipping, setup, quality, or trust concerns? |
| Offer clarity | Is the discount, bundle, free shipping, guarantee, trial, or urgency clear and consistent? |
| Platform fit | Does the format match the platform's native behavior and user attention pattern? |
| Message match | Does the landing page confirm the same promise, product, offer, and evidence? |
| Risk control | Are claims, disclosures, rights, and customer promises safe enough to reuse or scale? |

## Creative Skeleton

Use this extraction table:

| Layer | Notes |
|---|---|
| First frame / first line | Exact visual or sentence that stops the scroll |
| Hook type | Problem, result, curiosity, contrarian, identity, social proof, demo, offer, comparison |
| Audience | Persona, situation, pain point, buying trigger |
| Promise | What change the ad implies or states |
| Product role | Hero solution, supporting tool, status symbol, convenience, risk reducer |
| Proof | Demo, before/after, review, creator experience, data, comparison, guarantee |
| Objections answered | Price, trust, size, setup, durability, shipping, return, compatibility |
| CTA | What the viewer is asked to do and why now |
| Landing-page dependency | What the page must show immediately to avoid expectation mismatch |

## Video Timeline Extraction

When a video file has been preprocessed, use `review_notes.md`, `transcript.md`, and the extracted frames to build this timeline:

| Time | Spoken / text overlay | Visual | Creative job | Notes |
|---:|---|---|---|---|
| 0-3s | Hook or first line | First frame and scroll-stopper | Stop scroll | Is product/category clear enough? |
| 3-8s | Problem or desire | User scenario / product reveal | Build relevance | Is the target buyer obvious? |
| 8-15s | Main promise | Demo / result / transformation | Create belief | Is proof shown or only claimed? |
| 15-25s | Objection handling | Details / comparison / review | Reduce friction | What page section must support this? |
| Final | CTA / offer | Button, product, discount, urgency | Drive click | Is the CTA matched to funnel stage? |

Key-frame review priorities:

1. First frame: Can it stop the scroll without sound?
2. Product reveal: Is the product visible early enough?
3. Proof frame: Does the viewer see evidence, not just hear a claim?
4. Offer frame: Is price, bundle, discount, or urgency legible?
5. Final frame: Does the user know the next action?

Default to about 5 frames. Extract more only when the user asks for dense storyboard analysis, the ad is unusually long, or the creative changes scenes very quickly.

If the transcript and frames disagree, trust the mismatch as a diagnosis point. For example, a voiceover may promise "easy setup" while the visuals never show setup; route that to the next creative test or landing-page proof block.

## Transcript Review

When `transcript.md` is available, extract these items before writing the teardown:

| Transcript Item | How To Use It |
|---|---|
| First spoken line | Judge whether the hook is immediate, buyer-relevant, and concrete |
| Product naming | Confirm when the brand/product/category first appears |
| Core promise | Separate the stated benefit from inferred benefits |
| Feature list | Turn spoken features into testable ad variables |
| Proof language | Check whether the voiceover proves or merely asserts the claim |
| CTA / next step | Confirm whether the ad asks for a click, purchase, comparison, or comment |

For video ads, quote or paraphrase the transcript timestamps when useful. For example: `0.00-2.04 opens with a broad home-gym setup line, while the product promise appears at 5.16`.

If transcription is unavailable, do not pretend spoken claims were verified. Write that the analysis is based on visible frames and captions only.

## Reusable Variable Map

Convert every teardown into variables the team can test:

| Variable | Examples |
|---|---|
| Hook angle | Problem-first, result-first, myth-busting, "I wish I knew", founder story, social proof |
| Opening visual | Face-to-camera, product in use, before/after, mistake shot, comparison table, unboxing |
| Persona | Beginner, busy parent, office worker, athlete, gift buyer, price-sensitive buyer |
| Proof type | Live demo, stress test, close-up detail, review montage, creator testimonial, data point |
| Offer frame | Save money, save time, bundle value, risk reversal, limited drop, free shipping |
| Format | UGC talk, silent demo, meme, listicle, problem-solution, founder POV, review compilation |
| CTA | Shop now, take quiz, claim discount, compare sizes, see bundles, read reviews |
| Page match | Hero headline, product media, review block, FAQ, sizing chart, shipping/returns block |

## Diagnosis Patterns

### High CTR, Low CVR

Likely causes:
- Hook overpromises or attracts the wrong audience.
- Product or price is revealed too late.
- Ad promise does not match landing page hero.
- Creative sells curiosity but page asks for immediate purchase.

Action:
- Rewrite the hook to include product category or buyer situation earlier.
- Add proof before the CTA.
- Align landing-page headline, first image, offer, and FAQ with the ad promise.

### Good Watch Time, Low Click

Likely causes:
- Entertaining but weak commercial intent.
- CTA appears too late or lacks a reason to click.
- Viewer understands content but not product value.

Action:
- Add a mid-video product reveal.
- Add a direct use case or result.
- Test an offer or comparison ending.

### High Add-to-Cart, Low Purchase

Likely causes:
- Shipping, taxes, delivery time, payment, or return policy surprises.
- Discount code or offer mismatch.
- Trust gap appears at checkout.

Action:
- Add shipping/returns clarity to the ad-page path.
- Check offer consistency across ad, product page, cart, checkout, and email.
- Route checkout issues to operations, not only creative.

### High Engagement, Weak Sales

Likely causes:
- Content is culturally interesting but not buyer-qualified.
- Comments discuss entertainment, not purchase objections.
- Creator audience does not match product buyer.

Action:
- Separate brand/awareness content from conversion content.
- Mine comments for objections and rewrite into product-page FAQ or retargeting ads.
- Test buyer-persona hooks instead of broad viral hooks.

## Output Templates

### Single Creative Teardown

```markdown
**一句话判断**
这条素材的核心机会是...，主要风险是...

**素材骨架**
| 层级 | 拆解 |
|---|---|
| 首帧/开头 | ... |
| Hook | ... |
| 目标用户 | ... |
| 核心承诺 | ... |
| 证据 | ... |
| 反对意见处理 | ... |
| CTA | ... |

**有效点**
- ...

**问题与风险**
- ...

**可复用变量**
| 变量 | 可复用方式 |
|---|---|
| Hook | ... |
| 证明方式 | ... |
| 画面结构 | ... |
| CTA | ... |

**下一轮测试**
1. ...
2. ...
3. ...

**需要交接**
- 商品页：...
- 广告投放：...
- 客服/履约：...
```

### Creative Testing Matrix

```markdown
| Test | Hypothesis | Variable | Control | Variant | Primary metric | Guardrail |
|---|---|---|---|---|---|---|
| Hook A/B | ... | Opening line | ... | ... | CTR / 3s view | CVR / CPA |
| Proof A/B | ... | Proof type | ... | ... | ATC rate | Refund / complaint |
| Offer A/B | ... | Offer frame | ... | ... | Purchase CVR | AOV / margin |
```

## Rewrite Rules

- Make hooks concrete: name the user, situation, problem, or result.
- Bring the product into view before the viewer forgets why they are watching.
- Show proof before asking for purchase.
- Do not use a claim in paid ads unless the product page can substantiate it.
- Keep the CTA aligned with funnel stage: cold traffic needs understanding; warm traffic can take a stronger offer.
- For ecommerce, every strong ad should create at least one page task: hero match, proof block, FAQ, review highlight, bundle, sizing, shipping, or return reassurance.
