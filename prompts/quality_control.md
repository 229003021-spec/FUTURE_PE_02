# Quality Control Framework & Prompt-Improvement Playbook (`quality_control.md`)

**System:** AI-Powered UGC Ad Generation Prompt System  
**Compatibility:** ChatGPT, Claude, Gemini  
**Purpose:** Objective **100-point scoring rubric**, mandatory **compliance hard-fail gates**, reusable **AI QA Evaluator Prompt**, and systematic **prompt-iteration playbook** to ensure every generated UGC ad is authentic, accurate, platform-native, and agency-ready before launch.

---

## 1. Scoring Rubric (100 Points Total)

Score every generated advertisement, script, hook set, or adapted variant across all **8 required dimensions**:

| # | Dimension | Max Points | Excellent (Full Score) | Acceptable (~70%) | Weak (< 50%) |
| :--- | :--- | :---: | :--- | :--- | :--- |
| 1 | **Authenticity** | **15** | Reads like a real person speaking naturally to a friend; natural contractions, everyday setting, zero salesy clichés or fake hype. | Mostly conversational, with 1–2 slightly stiff or scripted phrases. | Sounds like a corporate brochure, TV ad, or robotic AI listicle. |
| 2 | **Hook Strength** | **15** | First 1–3 seconds (≤ 14 words) create immediate tension, curiosity, or recognition across spoken line + text + visual. | Decent opening line, but slightly slow (> 3s) or missing visual/text synergy. | Generic greeting (*"Hey guys, today..."*), brand-first intro, or weak clickbait. |
| 3 | **Audience Relevance** | **12** | Mirrors exact vocabulary, frustrations, budget reality, and stage of `[TARGET_AUDIENCE]`. | Broadly relevant to the category, misses specific sub-segment nuances. | Speaks to a generic "everyone" audience; ignores real buying context. |
| 4 | **Clarity** | **12** | One core message, crisp logical flow (Problem → Situation → Product → Solution → CTA), easily understood on mute. | Understandable on a second read/watch, slightly crowded with extra points. | Confusing structure, jargon overload, or too many competing messages. |
| 5 | **Conversion Intent** | **12** | Friction-matched CTA aligned cleanly to `[CAMPAIGN_GOAL]`; anticipates & lowers a real purchase objection. | Includes a CTA, though generic or slightly mismatched to the funnel stage. | Missing CTA, awkward hard-sell pivot, or wrong CTA for campaign objective. |
| 6 | **Platform Suitability** | **12** | Native duration, pacing, aspect ratio, safe zones, sound-off legibility, and native mechanics (e.g., Stories stickers, Shorts payoff). | Generally works vertically, lacks placement-specific adaptation. | Copy-pasted cross-platform script ignoring UI, mute behavior, or pacing. |
| 7 | **Brand Consistency** | **10** | Captures exact brand voice, values, and visual restraint (e.g., calm, clinical, transparent for The Ordinary). | Acceptable tone, minor drift toward generic influencer slang. | Contradicts brand identity (e.g., loud miracle hype for an anti-hype brand). |
| 8 | **Accuracy of Product Claims** | **12** | 100% grounded in verified Day 1 facts; includes required safety/usage disclaimers; zero unverified stats or invented testimonials. | Accurate core claims, minor ambiguity (e.g., omits regional price caveat). | Unsupported performance claim, invented stat, or missing safety note. |
| | **TOTAL** | **100** | | | |

> **Day 4 Portfolio Evaluation Alignment Note:** This operational Day 2 rubric emphasizes **Clarity (12)** for quick draft QA. For formal portfolio audits (see `FINAL_PROJECT_EVALUATION.md`), the weighted evaluation rubric uses: *Authentic UGC Tone (20), Hook Effectiveness (15), Audience Relevance (15), Storytelling Quality (15), Conversion Intent (15), Platform Suitability (10), Brand Consistency (5), Accuracy & Credibility (5) = 100*. Both enforce the identical Hard-Fail Gates below.

---

## 2. Hard-Fail Compliance Gates (Automatic Rejection)

Regardless of the numeric score out of 100, **immediately fail and regenerate** any output that triggers **any** of the following:

- **HF-1 | Fabricated Testimonial or Fake Experience:** Inventing *"I used this for 4 weeks and my skin/results completely transformed!"* or fictional customer quotes without verified source consent.
- **HF-2 | Unsupported Medical, Performance, or Statistical Claim:** Inventing percentages, clinical timelines, *"cures," "erases pores," "guaranteed results,"* or unverified *"sells every X seconds"* claims.
- **HF-3 | Missing Critical Safety Framing:** Promoting potent/restricted products (e.g., high-strength chemical peels like *AHA 30% + BHA 2% Peeling Solution*, supplements, or financial/health products) without required caution/usage framing.
- **HF-4 | Competitor Defamation or Fake Urgency:** Unverified attacks on named competitors, fake promo codes, or fabricated *"ends tonight!"* scarcity.
- **HF-5 | Unfilled Placeholders or Prompt Leakage:** Leftover `[PRODUCT_NAME]` tokens, meta commentary, or broken structure.

---

## 3. Score Bands & Release Decisions

| Score Band | Status | Required Action |
| :--- | :--- | :--- |
| **90 – 100** *(0 Hard Fails)* | **✅ Approve for Production** | Clear to brief creators, record, or run paid creative tests. |
| **75 – 89** *(0 Hard Fails)* | **🟡 Minor Polish** | Targeted human/prompt edits on the 1–2 lowest-scoring dimensions, then re-check. |
| **60 – 74** *(0 Hard Fails)* | **🟠 Revise & Re-Score** | Diagnose failed dimensions using Section 5 below, tighten prompt constraints, and regenerate. |
| **< 60** *(or ANY Hard Fail)* | **🔴 Reject & Regenerate** | Do **not** publish. Audit input research completeness and apply prompt patch clauses before re-running. |

---

## 4. Reusable AI Quality-Control Evaluator Prompt

Copy-paste this into ChatGPT, Claude, or Gemini (ideally in a **fresh chat** so the evaluator isn't biased by having just written the ad) to score any generated output objectively.

```markdown
# ROLE
You are a strict, independent Paid Social QA Auditor, Brand Compliance Reviewer, and Senior Performance Marketing Director. You do NOT give generous scores to be polite—you catch every weak hook, robotic phrase, platform mismatch, and unverified claim before ad spend is wasted.

# OBJECTIVE
Evaluate the candidate UGC advertisement inside `[GENERATED_AD_CONTENT]` against the verified facts in `[VERIFIED_RESEARCH_INPUT]` and the target specs below, using the exact **100-point rubric** and **Hard-Fail Gates**.

# INPUT VARIABLES
- **Business Name:** [BUSINESS_NAME]
- **Product / Service Name:** [PRODUCT_NAME]
- **Target Audience:** [TARGET_AUDIENCE]
- **Platform & Target Duration:** [PLATFORM] | [VIDEO_DURATION]
- **Preferred Brand Tone:** [BRAND_TONE]
- **Campaign Objective & CTA:** [CAMPAIGN_GOAL] | [CTA_PREFERENCE]
- **Verified Research & Safety Facts:** [VERIFIED_RESEARCH_INPUT]
- **Forbidden Claims / Exclusions:** [EXCLUSIONS_AND_CLAIMS_TO_AVOID]
- **Candidate UGC Content to Evaluate:** [GENERATED_AD_CONTENT]

# SCORING RUBRIC (100 PTS)
1. Authenticity (0–15)
2. Hook Strength (0–15)
3. Audience Relevance (0–12)
4. Clarity (0–12)
5. Conversion Intent (0–12)
6. Platform Suitability (0–12)
7. Brand Consistency (0–10)
8. Accuracy of Product Claims (0–12)

# HARD-FAIL CHECKS (PASS / FAIL)
- HF-1: Zero fabricated testimonials or fake personal outcome stories
- HF-2: Zero unsupported medical, performance, or statistical claims
- HF-3: Required safety/usage/authenticity caveats included where applicable
- HF-4: Zero competitor defamation, fake discounts, or false urgency
- HF-5: Zero unfilled `[PLACEHOLDERS]` or meta-prompt leakage

# EXPECTED OUTPUT FORMAT

## 1. Executive Verdict
- **Total Score:** [X] / 100
- **Hard-Fail Triggered?** `Yes (list IDs)` / `No`
- **Decision:** `Approve (90–100)` / `Minor Polish (75–89)` / `Revise & Re-Score (60–74)` / `Reject (<60 or Hard Fail)`

## 2. Dimension-by-Dimension Scorecard
| Dimension | Score | Evidence from Draft (Exact Quote or Observation) | Specific Issue to Fix |
| :--- | :---: | :--- | :--- |
| Authenticity | X/15 | ... | ... |
| Hook Strength | X/15 | ... | ... |
| Audience Relevance | X/12 | ... | ... |
| Clarity | X/12 | ... | ... |
| Conversion Intent | X/12 | ... | ... |
| Platform Suitability | X/12 | ... | ... |
| Brand Consistency | X/10 | ... | ... |
| Accuracy of Product Claims | X/12 | ... | ... |

## 3. Hard-Fail Compliance Log
| Gate | Result | Notes |
| :--- | :---: | :--- |
| HF-1 Fabricated Testimonials | PASS / FAIL | ... |
| HF-2 Unsupported Claims/Stats | PASS / FAIL | ... |
| HF-3 Safety/Usage Caveats | PASS / FAIL | ... |
| HF-4 Defamation / Fake Urgency | PASS / FAIL | ... |
| HF-5 Placeholders / Leakage | PASS / FAIL | ... |

## 4. Prioritized Fix List (Top 3 High-Impact Edits)
1. **[Highest-impact issue]:** Exact rewrite suggestion or prompt patch.
2. **[Second issue]:** Exact rewrite suggestion or prompt patch.
3. **[Third issue]:** Exact rewrite suggestion or prompt patch.
```

---

## 5. Diagnostic Prompt-Improvement Playbook

When generated outputs repeatedly score below target on a specific dimension, **fix the prompt system itself** rather than manually patching every ad.

| Weak Dimension | Typical Failure Pattern | Root Prompt Cause | Copy-Paste Prompt Patch Clause |
| :--- | :--- | :--- | :--- |
| **Authenticity** | Phrases like *"unlock your potential," "elevate your routine," "game-changer"* | Vague tone label (e.g., "friendly") without banned words or pacing constraints | `"Write at an 8th-grade spoken reading level. Use contractions and 8–15 word sentences. Strictly forbid: game-changer, miracle, elevate, unlock, obsessed, run don't walk, holy grail."` |
| **Hook Strength** | Slow intro (*"Hi guys! Today I wanted to talk about..."*), hook > 3s | Missing word cap or triple-layer hook requirement (audio + text + visual) | `"Start mid-thought on a concrete problem or mistake. Maximum 12 spoken words (≤ 3 sec). Include a 3–7 word on-screen text hook and a physical action in Frame 1."` |
| **Audience Relevance** | Generic benefits that apply to anyone | `[TARGET_AUDIENCE]` only states age/gender without context or friction | `"Anchor the relatable situation in one specific daily moment experienced by [TARGET_AUDIENCE] (e.g., humid commute, 8 AM class rush, checkout hesitation) using their exact wording."` |
| **Clarity** | Cramming 5 product benefits into a 20-second ad | No limit on claims per video | `"Focus on ONE core problem, ONE key mechanism/USP, and ONE objection fix. Cut every secondary feature not needed to make the single argument land."` |
| **Conversion Intent** | Abrupt *"Buy now!"* or dead ending with no next step | `[CAMPAIGN_GOAL]` not mapped to friction level | `"Bridge naturally from the solution into a single low-friction CTA matching [CAMPAIGN_GOAL]. Restate the exact destination/next step in both voiceover and on-screen text."` |
| **Platform Suitability** | Same 40s talking-head pasted across Stories, Shorts, and Paid Feed | Missing placement rules (mute, safe zones, card breaks) | `"Assume 100% muted autoplay on Feed. Require on-screen text captions summarizing every beat. Keep text inside center 9:16 safe zones clear of top headers and right/bottom UI icons."` |
| **Brand Consistency** | Calm/clinical brand suddenly sounds bubbly, frantic, or hype-driven | Brand voice traits not paired with "anti-traits" | `"Tone guardrails — Sound like: [3 traits]. Never sound like: [3 forbidden anti-traits]. Reject exclamation-mark overload (max 1 per script)."` |
| **Accuracy of Claims** | Model fills missing details with realistic-sounding fake stats or testimonials | No strict grounding or uncertainty rule | `"Treat [VERIFIED_FACTS] as your sole factual universe. If a detail (price, percentage, timeline, review) is absent, omit it or qualify it explicitly. Never invent personal before/after stories."` |

### Continuous Feedback Loop (Agency Workflow)
```text
Day 1 Research → Modules A–E Generate Draft → Fresh-Session QC Audit (Section 4)
       ↑                                                ↓
Update Prompt Patch Clause  ←  Score < 90 or Hard Fail?
                                                        ↓ No (90–100, 0 Hard Fails)
                                      Creator Brief / Shoot / Paid Test → Feed Live Performance
                                      (3s Hook Rate, Hold Rate, CTR, CPA) Back into Module B & C
```

---

## 6. Brand-Specific QA Guardrails (Example: The Ordinary)

When auditing UGC outputs for **The Ordinary**, verify these extra brand-specific checks derived from `DAY_1_BUSINESS_RESEARCH.md`:

- **No Pseudoscience Buzzwords:** Echoing *The Periodic Fable™*, reject phrases like *"poreless," "medical-grade miracle," "wrinkle erasing," "toxic-free clean beauty,"* or *"magic glow."*
- **Dosage & Layering Honesty:** When featuring *Niacinamide 10% + Zinc 1%* or *Hyaluronic Acid 2% + B5*, check that pilling/stickiness advice stays practical (2–3 drops, pat gently, layer lightest to heaviest).
- **Safety Framing on Strong Actives:** Any ad referencing *AHA 30% + BHA 2% Peeling Solution*, *Glycolic Acid 7%*, or *Retinol* must reflect careful use (e.g., patch testing, frequency limits, avoiding conflicting actives—never daily abuse).
- **Authorized-Channel Integrity:** When mentioning where to buy, point viewers to official/authorized channels (`theordinary.com`, Sephora, Ulta, or verified regional retailers like Nykaa, Sephora India, Tira, Myntra) to protect against third-party counterfeits.
- **Price & Velocity Accuracy:** Qualify indicative regional prices (confirm live local retail pricing before publishing) and avoid unverified single-SKU *"sells every X seconds"* claims unless quoting a live official release.
