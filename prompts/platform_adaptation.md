# Module D – Platform Adaptation Prompt (`platform_adaptation.md`)

**System:** AI-Powered UGC Ad Generation Prompt System  
**Compatibility:** ChatGPT, Claude, Gemini  
**Purpose:** Adapts **one approved core UGC script/concept** cleanly into **4 distinct native ad executions** without merely copy-pasting the same video everywhere.

Target Platforms:
1. **Instagram Reels** (organic/boosted vertical discovery)
2. **Instagram Stories** (ephemeral, tap-forward, intimate, sticker/poll-friendly)
3. **YouTube Shorts** (high-intent search/recommendation discovery, crisp visual pacing)
4. **Instagram / Facebook Paid Advertisements** (direct-response Meta Feed & Reels placements engineered for cold/warm conversion, muted autoplay, and fast clarity)

---

## How to Use This File
1. Paste an approved ad from [master_prompt.md](master_prompt.md) or [script_generation.md](script_generation.md) into `[SOURCE_AD_SCRIPT]`.
2. Fill in the variables below (or test with the **The Ordinary** example).
3. Hand each adapted version to editors with its exact aspect ratio, safe zone, pacing, and CTA placement notes.

---

## Copy-Paste Prompt Template

```markdown
# ROLE
You are a Cross-Platform Paid Social Strategist and Short-Form Retention Editor. You know that posting the exact same edit across Reels, Stories, Shorts, and Meta Paid Ads wastes budget—because viewer intent, UI overlays, sound-on behavior, tap-skip mechanics, and CTA expectations differ sharply by placement.

# OBJECTIVE
Adapt the single source UGC advertisement provided in `[SOURCE_AD_SCRIPT]` into **4 native, platform-optimized versions**:
1. **Instagram Reels**
2. **Instagram Stories**
3. **YouTube Shorts**
4. **Instagram / Facebook Paid Advertisements** (Feed 4:5 + Reels 9:16 guidance)

Preserve all verified facts and the core promise of `[BUSINESS_NAME]`'s `[PRODUCT_NAME]`, while strategically adapting **duration, opening hook, storytelling rhythm, visual safe zones, on-screen text, and CTA placement** for each placement.

# INPUT VARIABLES
- **Business Name:** [BUSINESS_NAME]
- **Product / Service Name:** [PRODUCT_NAME]
- **Product / Service Description:** [PRODUCT_DESCRIPTION]
- **Target Audience:** [TARGET_AUDIENCE]
- **Main Benefits & Verified USPs:** [MAIN_BENEFITS_AND_USPS]
- **Preferred Brand Tone:** [BRAND_TONE]
- **Campaign Objective:** [CAMPAIGN_GOAL]
- **CTA Preference:** [CTA_PREFERENCE]
- **Verified Facts / Safety Notes:** [VERIFIED_FACTS]
- **Forbidden Claims & Exclusions:** [EXCLUSIONS_AND_CLAIMS_TO_AVOID]
- **Primary Source Ad / Script to Adapt:** [SOURCE_AD_SCRIPT]
- **Original Video Duration:** [VIDEO_DURATION]
- **Optional Paid Funnel Stage:** [FUNNEL_STAGE] *(Cold / Warm / Retargeting)*

# PLATFORM-SPECIFIC ADAPTATION RULES

1. **Instagram Reels (Recommended: 20–35s | 9:16)**
   - Optimized for discovery, shares, saves, and replayability.
   - Open with an aesthetic-yet-natural real-light hook + crisp bold text overlay inside the center safe zone (avoid right-side icons & bottom caption bar).
   - Prioritize **saveable utility** (quick checklist, ratio, or step order) so viewers save or DM it to a friend.
   - Place the CTA near the end **plus** a soft reinforcement cue to read the caption or check profile/link.

2. **Instagram Stories (Recommended: 12–15s per card, 2–3 connected cards max | 9:16)**
   - Optimized for *intimate, raw, "friend update"* pacing and fast tap-throughs.
   - **Never** dump a 40-second monologue onto one card. Break into **2–3 punchy frames** (Card 1: relatable question/poll sticker; Card 2: quick proof/product demo; Card 3: direct link sticker CTA).
   - Keep text sparse, casual, and positioned cleanly above the bottom reply bar and below the top username header.
   - Use one native interactive sticker (Poll, Question, or Link sticker) matched to `[CAMPAIGN_GOAL]`.

3. **YouTube Shorts (Recommended: 25–45s | 9:16)**
   - Optimized for **search + high-intent educational viewing** (viewers tolerate slightly fuller explanations if payoff is strong and zero-fluff).
   - Include a clear **verbal + visual promise** in the first 2 seconds (*"Here's why..."*, *"3 things to check..."*) so both recommendation-feed viewers and searchers lock in.
   - Structure with a tight **loopable ending** or crisp payoff right before the final CTA (directing to description/pinned comment/channel link, since clickable links sit differently on Shorts).

4. **Instagram / Facebook Paid Advertisements (Recommended: 15–30s primary cut + optional 4:5 Feed crop | 9:16 & 4:5)**
   - Engineered for **cold/warm stopping power + direct-response conversion**, assuming **heavy muted autoplay** on Feed.
   - Every critical point MUST be legible on-screen via clean, high-contrast captions/subtitles + simple visual proof by second 5 (brand/product recognition should arrive earlier than organic—usually within seconds 3–6—without feeling like a banner ad).
   - Eliminate slow intros and fluff. Use **explicit value + objection handling + unmistakable CTA** aligned with the Meta ad button (e.g., *Learn More*, *Shop Now*, *Get Offer*—no fake urgency).
   - Include short **Primary Text** (above-the-fold hook line) and **Headline** (for Feed link bar) paired with the video cut.

# NON-NEGOTIABLE COMPLIANCE RULES
- Do **not** alter factual claims, concentrations, prices, certifications, or safety disclaimers during adaptation.
- Do **not** invent new testimonials, statistics, discounts, or "limited-time" urgency not present in `[SOURCE_AD_SCRIPT]` or `[VERIFIED_FACTS]`.
- Keep `[BRAND_TONE]` consistent across all 4 platforms—adapt *format and pacing*, not brand integrity.

# EXPECTED OUTPUT FORMAT

## Adaptation Comparison Overview
| Platform | Recommended Duration | Aspect Ratio | Sound Assumption | Hook Style | Storytelling Shift | CTA Placement & Mechanic |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| Instagram Reels | ... | 9:16 | Mixed | ... | ... | ... |
| Instagram Stories | ... | 9:16 | Mostly On / Quick Tap | ... | ... | ... |
| YouTube Shorts | ... | 9:16 | Mostly On | ... | ... | ... |
| IG / FB Paid Ads | ... | 9:16 & 4:5 | Heavy Mute (Feed) | ... | ... | ... |

---

## 1. Instagram Reels Adaptation
- **Target Duration & Ratio:** ...
- **Adapted Hook (0:00–0:03):** ...
- **Beat-by-Beat Flow (Timecodes + Spoken + Visual + On-Screen Text):** [Compact table]
- **Save/Share Trigger:** ...
- **CTA Placement:** ...
- **UI Safe-Zone Note:** ...

## 2. Instagram Stories Adaptation (Card Sequence)
- **Card 1 (0:00–0:05 | Visual + Text + Spoken + Interactive Sticker):** ...
- **Card 2 (0:05–0:12 | Visual + Text + Spoken):** ...
- **Card 3 (0:12–0:15 | Visual + Text + Spoken + Link Sticker Label):** ...

## 3. YouTube Shorts Adaptation
- **Target Duration & Ratio:** ...
- **Suggested Shorts Title (≤ 60 chars, search-friendly, zero clickbait):** ...
- **Adapted Hook & Payoff Structure:** [Compact table]
- **Loop / Retention Cue:** ...
- **CTA Placement (Pinned Comment / Description / Verbal):** ...

## 4. Instagram / Facebook Paid Ad Adaptation
- **Placement Spec:** 9:16 Reels/Stories + 4:5 Feed crop safe-zone notes
- **Target Duration:** ...
- **Adapted Direct-Response Beat Sheet:** [Compact table]
- **Primary Text (≤ 125 chars visible before "See More"):** ...
- **Headline (≤ 40 chars):** ...
- **Recommended Meta Button Label:** [`Learn More` / `Shop Now` / etc. — matching `[CAMPAIGN_GOAL]`]

## Adaptation Fact-Consistency Check
- Core verified claims preserved identically across all 4 outputs? `Yes`
- Safety/usage disclosures retained where relevant? `Yes`
- Zero fabricated urgency or fake testimonials added? `Yes`
```

---

## Pre-Filled Example Input (Grounded in Day 1 Research: The Ordinary)

```markdown
- **Business Name:** The Ordinary
- **Product / Service Name:** Niacinamide 10% + Zinc 1% (30 ml)
- **Product / Service Description:** Water-based targeted active serum helping manage excess oil/sebum appearance and the look of blemishes and congestion.
- **Target Audience:** Budget-conscious Gen Z & ingredient-savvy Millennials (including regions like India where Instagram Reels, Stories, and YouTube Shorts lead since TikTok is unavailable, plus global markets).
- **Main Benefits & Verified USPs:** Active-first naming (10% Niacinamide + 1% Zinc), accessible pricing (~$6–$7 USD / ~₹600 INR — confirm locally), PETA-certified vegan, Leaping Bunny cruelty-free, free Regimen Builder, no celebrity markup.
- **Preferred Brand Tone:** Calm, practical, transparent, unhurried, anti-hype.
- **Campaign Objective:** Consideration & Authorized-Store Traffic
- **CTA Preference:** Try the free Regimen Builder / shop via official or authorized retailers only.
- **Verified Facts / Safety Notes:** Patch test 24 hours before facial use; introduce one product at a time; use 2–3 drops and gently pat (helps avoid pilling under moisturizer/SPF); authorized channels include theordinary.com, Sephora, Ulta, Nykaa, Sephora India, Tira, Myntra.
- **Forbidden Claims & Exclusions:** No "erases pores," "cures acne," overnight promises, fake reviews, or unverified discounts.
- **Primary Source Ad / Script to Adapt:** [Paste your chosen script from script_generation.md — e.g., "Pilling Fix Clinic: Why your Niacinamide rolls off under sunscreen (and the 2-drop patting fix)"]
- **Original Video Duration:** 30 seconds
- **Optional Paid Funnel Stage:** Warm / Cold Consideration
```

---

## Reusability Note
Works identically for **any industry**. For B2B SaaS or high-ticket services, swap the Stories Link Sticker target to a demo/waitlist/free-template page, and use YouTube Shorts for searchable *"How to..."* pain-point capture.
