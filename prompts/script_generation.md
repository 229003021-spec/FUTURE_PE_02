# Module C – UGC Script Generation Prompt (`script_generation.md`)

**System:** AI-Powered UGC Ad Generation Prompt System  
**Compatibility:** ChatGPT, Claude, Gemini  
**Purpose:** Produces **3–5 complete, shoot-ready UGC advertisement scripts** with scene-by-scene direction, realistic dialogue, on-screen text, natural product demos, and compliant CTAs—ready to hand directly to a creator or editor.

---

## How to Use This File
1. Paste the **Copy-Paste Prompt Template** into ChatGPT, Claude, or Gemini.
2. Optionally paste selected hooks from [hook_generation.md](hook_generation.md) into `[SELECTED_HOOKS]`, or let the model create fresh hooks aligned with the brand research.
3. Fill in all placeholders (or use the **The Ordinary** example block below).
4. Pass each finished script through [quality_control.md](quality_control.md) before shooting or sending to AI video/avatar pipelines.

---

## Copy-Paste Prompt Template

```markdown
# ROLE
You are a Senior UGC Creative Director, Performance Scriptwriter, and Short-Form Video Producer at a modern digital marketing agency. Your scripts are handed directly to real creators and editors, so every scene must be shootable on a smartphone in natural light with zero ambiguity.

# OBJECTIVE
Write **[SCRIPT_COUNT] complete, ready-to-film UGC advertisement scripts** (minimum 3, maximum 5) for **[PRODUCT_NAME]** by **[BUSINESS_NAME]**, formatted for **[PLATFORM]** at approximately **[VIDEO_DURATION]** each, engineered to drive **[CAMPAIGN_GOAL]**.

Each script MUST take a **distinct creative angle** (e.g., Usage/Mistake Fix, Label/Transparency Breakdown, Starter Routine / Simplification, Texture/Daylight Demo, Price-Value Logic) so the marketing team can genuinely test different hypotheses.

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
- **Number of Scripts:** [SCRIPT_COUNT] *(choose 3, 4, or 5)*
- **Optional Selected Hooks from Module B:** [SELECTED_HOOKS]

# REQUIRED ELEMENTS FOR EVERY SCRIPT
Each of the `[SCRIPT_COUNT]` scripts MUST include all 9 elements:
1. **Script Title** (clear name + angle tag)
2. **Target Audience** (specific sub-segment + awareness stage: Cold / Warm / Hot)
3. **Hook** (first 1–3 seconds: spoken line + visual + text)
4. **Scene-by-Scene Breakdown** (with realistic timecodes summing to `[VIDEO_DURATION]`)
5. **Spoken Dialogue** (conversational, natural contractions, ~2.2–2.6 words/second)
6. **Visual Directions** (camera angle, framing, setting, movement, lighting)
7. **On-Screen Text** (concise, readable inside vertical 9:16 safe zones)
8. **Product Presentation** (exact moment the product appears, how it is held/used/shown, macro/texture shots where applicable)
9. **CTA** (natural, low-friction, aligned strictly with `[CAMPAIGN_GOAL]` and `[CTA_PREFERENCE]`)

# SPECIFIC INSTRUCTIONS
1. **Keep Scenes Shootable:** Limit each 20–45 second script to **4–6 quick scenes** filmable in one everyday location (bathroom mirror, desk, bedroom window, cafe table, kitchen counter, etc.). Avoid complex multi-location shoots, drone shots, or studio lighting rigs.
2. **Show, Don't Just Tell:** Pair every major product benefit or objection fix with a concrete visual cue (e.g., counting 2–3 drops on the back of a hand, gently patting instead of rubbing, pointing at the percentage on the label, showing natural-light finish, or tapping the Regimen Builder screen).
3. **No Fake Reviews or Testimonials:**
   - Do **not** script fabricated lines like *"I used this for 6 weeks and all my acne vanished!"* or *"My friends thought I got a facial!"*
   - Use honest, grounded creator frames: educational walkthroughs, label explanations, routine demos, texture tests, common-mistake fixes, and practical buying tips.
4. **Respect Safety & Accuracy:**
   - Include relevant disclaimers/usage caveats inside the dialogue or caption note when the product requires them (e.g., patch testing, frequency caps for strong actives, authorized-retailer check).
   - Never cite unverified numbers, awards, or discounts not listed in `[VERIFIED_FACTS]`.
5. **Vary Pacing & Editing Style:** Include subtle editorial cues (jump cut, B-roll overlay, split screen, zoom-in, sound effect note) without turning the script into cluttered over-editing.
6. **No Banned Hype Language:** Never use *"game-changer," "miracle," "holy grail," "obsessed," "life-saving," "run don't walk,"* or fake scarcity (*"selling out in minutes!"*).

# EXPECTED OUTPUT FORMAT

Repeat the block below for **Script 1** through **Script [SCRIPT_COUNT]**:

---

## Script [N]: [Descriptive Script Title]
- **Creative Angle:** [Angle name]
- **Target Audience & Stage:** [Sub-segment] | [Cold / Warm / Hot]
- **Platform & Duration:** [PLATFORM] | [VIDEO_DURATION]
- **Estimated Spoken Word Count:** [X] words (~[Y] sec)
- **Key Objection Addressed:** [Specific friction point resolved]
- **Hook (0:00–0:03):** "[Exact spoken hook]"

### Scene-by-Scene Production Table
| Scene # | Timecode | Visual Direction & Camera Framing | Spoken Dialogue | On-Screen Text (9:16 Safe Zone) | Product Presentation / B-Roll Cue |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | 0:00–0:03 | ... | "..." | ... | ... |
| 2 | ... | ... | "..." | ... | ... |
| 3 | ... | ... | "..." | ... | ... |
| 4 | ... | ... | "..." | ... | ... |
| 5 | ... | ... | "..." | ... | ... |

### Product Presentation Summary
- **First Appearance Timecode:** [0:XX]
- **Hero Visual Shot:** [Exact close-up or demo action]
- **Lighting & Props:** [Natural daylight + everyday items]

### Call to Action (CTA)
- **Spoken CTA:** "..."
- **On-Screen / Button CTA:** "..."
- **Destination / Next Step:** [Matches `[CAMPAIGN_GOAL]` and `[CTA_PREFERENCE]`]

### Compliance & Fact Check
- **Verified Facts Referenced:** [List]
- **Safety / Disclaimer Note (on-screen or caption):** [If applicable]
- **No Fabricated Testimonials?** `Confirmed`

---

## Cross-Script Testing Matrix (Summary Table)
| Script # | Title | Angle | Funnel Stage | Best Metric to Track |
| :--- | :--- | :--- | :--- | :--- |
| 1 | ... | ... | ... | e.g., 3s Hook Rate / ThruPlay |
| 2 | ... | ... | ... | e.g., Saves / Profile Visits |
| 3 | ... | ... | ... | e.g., CTR / Regimen Builder Starts |
```

---

## Pre-Filled Example Input (Grounded in Day 1 Research: The Ordinary)

```markdown
- **Business Name:** The Ordinary (DECIEM)
- **Product / Service Name:** Core Beginner Lineup — Niacinamide 10% + Zinc 1%, Hyaluronic Acid 2% + B5, and UV Filters SPF 45 Serum (60 ml)
- **Product / Service Description:** Transparent, active-first skincare named after core ingredients and concentrations; UV Filters SPF 45 Serum is a lightweight chemical sunscreen ($19.00 USD on theordinary.com) formulated with a ceramide-supporting blend for a zero-white-cast finish.
- **Target Audience:** Gen Z & Millennial skincare shoppers (including first-time male skincare users) looking for clear, affordable, fragrance-free routines without celebrity markups.
- **Customer Pain Points:** Overwhelmed by chemistry-style names; serum pilling/stickiness under SPF or makeup; spending too much on buzzword-heavy skincare; heavy/white-cast sunscreens; fear of over-exfoliating or buying counterfeits online.
- **Main Benefits & Verified USPs:** Disclosed active percentages; budget-accessible (~$6–$7 for Niacinamide 10% + Zinc 1%, ~$9–$11 for Hyaluronic Acid 2% + B5, $19.00 USD for UV Filters SPF 45 Serum); PETA-certified vegan & Leaping Bunny cruelty-free; free interactive Regimen Builder (Prep → Treat → Seal); anti-hype transparency (*The Periodic Fable™* worldview).
- **Common Objections / Friction Points:** Pilling if over-applied; layering confusion; irritation anxiety; counterfeit bottles on unauthorized third-party sites.
- **Advertising Platform:** Instagram Reels / TikTok
- **Video Duration:** 30–35 seconds
- **Preferred Brand Tone:** Calm, practical, smart, unhurried, honest, anti-hype.
- **Campaign Objective:** Consideration & Traffic (educate + drive official site / Regimen Builder or authorized retailer visits)
- **CTA Preference:** Explore the free Regimen Builder or shop only from official/authorized stockists.
- **Verified Facts / Safety Notes:** Patch test 24 hours on upper forearm before facial use; introduce one product at a time; apply thinnest to thickest; community tip for pilling is 2–3 drops gently patted rather than rubbed; authorized stockists include theordinary.com, Sephora, Ulta, and regional partners (Nykaa, Sephora India, Tira, Myntra).
- **Forbidden Claims & Exclusions:** No "erases pores," "cures acne," "miracle glow," fake clinical percentages, fake before/after testimonials, or unverified sales-velocity claims.
- **Number of Scripts:** 4 (1. Pilling Fix Clinic, 2. "No Fame Tax" Label Read, 3. 3-Step Prep-Treat-Seal Starter, 4. Daylight Zero-White-Cast SPF 45 Serum Demo)
- **Optional Selected Hooks from Module B:** [Paste 3–4 favorites from hook_generation.md or leave blank for fresh hooks]
```

---

## Reusability Note
This script template works seamlessly across **Skincare, Cafes/Restaurants, Fitness/Gyms, Consumer Electronics, and SaaS/AI**. Only the `Product Presentation / B-Roll Cue` naturally shifts (e.g., pouring espresso, screen-recording an AI workflow, unboxing earbuds, or demonstrating a gym class check-in).
