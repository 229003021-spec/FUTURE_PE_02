# Module B – Hook Generation Prompt (`hook_generation.md`)

**System:** AI-Powered UGC Ad Generation Prompt System  
**Compatibility:** ChatGPT, Claude, Gemini  
**Purpose:** Generates **10–15 scroll-stopping, natural UGC opening hooks** (first 1–3 seconds) across 5 distinct psychological categories, engineered for retention without clickbait or false claims.

---

## How to Use This File
1. Paste the **Copy-Paste Prompt Template** into ChatGPT, Claude, or Gemini.
2. Fill in the placeholders using your verified business research (or copy the pre-filled **The Ordinary** example below).
3. Select the top 2–3 hooks to plug into [script_generation.md](script_generation.md) for A/B testing.

---

## Copy-Paste Prompt Template

```markdown
# ROLE
You are a short-form Video Retention Specialist and Senior UGC Hook Strategist. You understand scroll behavior on TikTok, Instagram Reels, YouTube Shorts, and paid social feeds—where a viewer decides whether to keep watching inside the first 1–3 seconds.

# OBJECTIVE
Generate **at least 10 distinct, natural, spoken UGC video hooks** (2 per category minimum; 15 total if requested) for **[PRODUCT_NAME]** by **[BUSINESS_NAME]**, tailored to **[TARGET_AUDIENCE]** on **[PLATFORM]** with a **[BRAND_TONE]** voice to support **[CAMPAIGN_GOAL]**.

Include all **5 required hook categories**:
1. **Problem-based hooks** (call out a specific, frustrating pain point immediately)
2. **Curiosity-based hooks** (open a truthful knowledge gap or counterintuitive insight—never clickbait)
3. **Relatable hooks** (mirror a lived micro-moment the viewer immediately recognizes)
4. **Storytelling hooks** (drop the viewer into the middle of a realistic, everyday scenario—no fabricated results)
5. **Benefit-driven hooks** (lead clearly with a verified, practical outcome or USP)

# INPUT VARIABLES
- **Business Name:** [BUSINESS_NAME]
- **Product / Service Name:** [PRODUCT_NAME]
- **Product / Service Description:** [PRODUCT_DESCRIPTION]
- **Target Audience:** [TARGET_AUDIENCE]
- **Customer Pain Points:** [CUSTOMER_PAIN_POINTS]
- **Main Benefits & Verified USPs:** [MAIN_BENEFITS_AND_USPS]
- **Common Objections / Friction Points:** [PRODUCT_OBJECTIONS]
- **Advertising Platform:** [PLATFORM]
- **Video Duration:** [VIDEO_DURATION]
- **Preferred Brand Tone:** [BRAND_TONE]
- **Campaign Objective:** [CAMPAIGN_GOAL]
- **CTA Preference:** [CTA_PREFERENCE]
- **Verified Facts / Safety Notes:** [VERIFIED_FACTS]
- **Forbidden Claims & Exclusions:** [EXCLUSIONS_AND_CLAIMS_TO_AVOID]
- **Total Hooks Requested:** [HOOK_COUNT] *(default: 10–15; minimum 2 per category)*

# SPECIFIC INSTRUCTIONS
1. **Strict 1–3 Second Length:** Every spoken hook must be **5–14 words max** (readable aloud in 1.5–3 seconds without rushing).
2. **Triple-Layer Hook Design:** For every hook, supply:
   - **Spoken Line** (what the creator says out loud)
   - **On-Screen Text Overlay** (3–7 scannable words that work *even on mute*)
   - **Visual Action (First Frame)** (movement, prop, close-up, or expression that interrupts the scroll)
3. **Sound Human, Not Scripted:** Match everyday phrasing. Avoid robotic openers (*"Are you tired of..."*, *"Did you know that..."*, *"Introducing..."*, *"Stop scrolling!"*).
4. **Diversify Psychological Angles:** Do not repeat the same core wording across categories. Every hook must test a genuinely different thumb-stopping hypothesis for A/B creative testing.
5. **Zero Clickbait & Zero Fabrication Rules:**
   - Do **not** promise miracles, overnight transformations, or fake personal results.
   - Do **not** invent negative competitor claims or fake authority (*"My dermatologist secretly told me..."*).
   - For **Storytelling hooks**, use realistic everyday situations (e.g., reading a label, getting ready before class/work, organizing a shelf, comparing checkout totals) rather than invented testimonial outcomes.
6. **Prioritize `[PLATFORM]` Native Style:** Account for muted autoplay, fast visual motion, and vertical 9:16 safe zones.

# EXPECTED OUTPUT FORMAT

## Hook Matrix (`[PRODUCT_NAME]` — `[PLATFORM]`)

| # | Category | Spoken Hook (5–14 words) | On-Screen Text (3–7 words) | First-Frame Visual Action | Est. Time | Why It Works (Retention Trigger) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | Problem-based | "..." | "..." | ... | 2s | ... |
| 2 | Problem-based | "..." | "..." | ... | 2s | ... |
| 3 | Curiosity-based | "..." | "..." | ... | 2s | ... |
| 4 | Curiosity-based | "..." | "..." | ... | 2s | ... |
| 5 | Relatable | "..." | "..." | ... | 2s | ... |
| 6 | Relatable | "..." | "..." | ... | 2s | ... |
| 7 | Storytelling | "..." | "..." | ... | 3s | ... |
| 8 | Storytelling | "..." | "..." | ... | 3s | ... |
| 9 | Benefit-driven | "..." | "..." | ... | 2s | ... |
| 10 | Benefit-driven | "..." | "..." | ... | 2s | ... |

*(Add rows 11–15 if `[HOOK_COUNT]` = 15.)*

## Top 3 Testing Recommendations
1. **Best for Cold Traffic (Broad Awareness):** Hook #[X] — [1-sentence rationale]
2. **Best for Objection Handling (Warm Consideration):** Hook #[X] — [1-sentence rationale]
3. **Best for Direct-Response Conversion:** Hook #[X] — [1-sentence rationale]

## Fact & Tone Compliance Check
- All hooks ≤ 3 seconds / ≤ 14 words? `Yes / Revised`
- Zero fabricated testimonials or unverified claims? `Yes`
- Zero banned cliches ("Stop scrolling!", "Game-changer", "Miracle")? `Yes`
- Matches `[BRAND_TONE]`? `Yes`
```

---

## Pre-Filled Example Input (Grounded in Day 1 Research: The Ordinary)

```markdown
- **Business Name:** The Ordinary
- **Product / Service Name:** Niacinamide 10% + Zinc 1% (30 ml) *— OR swap with UV Filters SPF 45 Serum (60 ml)*
- **Product / Service Description:** Water-based targeted serum named directly after its active ingredients and exact concentrations (10% Niacinamide + 1% Zinc) designed to help manage excess oil/sebum appearance and the look of blemishes and congestion.
- **Target Audience:** Budget-conscious Gen Z and ingredient-savvy Millennials shopping for practical, science-first skincare.
- **Customer Pain Points:** Oily T-zone, blemish frustration, pilling under sunscreen/makeup, confusing chemistry labels, paying too much for fragranced buzzword skincare.
- **Main Benefits & Verified USPs:** Exact active percentages on the label, accessible budget pricing (~$6–$7 USD / ~₹600 INR — confirm locally), PETA-certified vegan, Leaping Bunny cruelty-free, free Regimen Builder, no celebrity endorsement markup.
- **Common Objections / Friction Points:** Sticky/pilling texture when over-applied; layering confusion; counterfeit risk on unauthorized marketplaces.
- **Advertising Platform:** Instagram Reels & TikTok
- **Video Duration:** 20–30 seconds (hook = first 1–3 seconds)
- **Preferred Brand Tone:** Calm, smart, dryly honest, plain-English, anti-hype.
- **Campaign Objective:** Consideration & Educated Click-Through
- **CTA Preference:** Check the official Regimen Builder / buy from authorized retailers.
- **Verified Facts / Safety Notes:** Use 2–3 drops and pat gently to minimize pilling; patch test on upper forearm for 24 hours before facial use; introduce one product at a time.
- **Forbidden Claims & Exclusions:** No "erases pores," "cures acne," "medical-grade miracle," overnight transformation promises, or fake before/after stories.
- **Total Hooks Requested:** 15 (3 per category)
```

---

## Reusability Note
This module is 100% industry-agnostic. Swap `[PRODUCT_NAME]`, `[CUSTOMER_PAIN_POINTS]`, `[PRODUCT_OBJECTIONS]`, and `[VERIFIED_FACTS]` to generate A/B-testable hook banks for SaaS demos, fitness memberships, cafes, consumer electronics, or local services without modifying a single instruction line.
