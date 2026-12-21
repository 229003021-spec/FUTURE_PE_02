# Day 5 – Functional Cross-Industry Prompt Testing (`documentation/functional_prompt_tests.md`)

**Test Date:** December 21, 2026  
**Prompt Tested:** Day 2 `master_prompt.md` (6-part UGC structure, pacing rules, anti-hype guardrails, anti-fabrication rules)  
**Test Scope:** 3 distinct industry inputs executed directly in-session using the exact placeholder schema from `master_prompt.md` with **zero structural edits to the master prompt**.

> **Integrity Disclosure:** Tests 1 and 2 use clearly labeled **synthetic/hypothetical test businesses** so no unverified claims are fabricated about real third-party gyms or cafes. Test 3 uses our verified Day 1 real business (**The Ordinary**). Every test explicitly distinguishes what was **actually executed in this session** from external tests **not executed**.

---

## Test 1 – Fitness Business *(Synthetic Test Input)*

### Input Variables Supplied
- **`[BUSINESS_NAME]`:** IronPath Studio *(synthetic local strength & mobility gym)*
- **`[PRODUCT_NAME]`:** 7-Day Beginner Strength Intro Pass
- **`[PRODUCT_DESCRIPTION]`:** Guided small-group intro sessions focusing on basic barbell/dumbbell form, mobility warmups, and zero-pressure onboarding.
- **`[TARGET_AUDIENCE]`:** Working adults (24–38) intimidated by crowded commercial gyms
- **`[CUSTOMER_PAIN_POINTS]`:** Feeling judged on the gym floor; not knowing what exercises to do; cancelling memberships after two weeks
- **`[MAIN_BENEFITS_AND_USPS]`:** Small group cap (max 8 per coach), coach-led form checks, no long-term lock-in on the intro pass
- **`[PRODUCT_OBJECTIONS]`:** "I'm too out of shape to start," fear of pushy sales tours
- **`[PLATFORM]` / `[VIDEO_DURATION]`:** Instagram Reels | 25s
- **`[BRAND_TONE]`:** Warm, calm, grounded, encouraging, zero drill-sergeant hype
- **`[CAMPAIGN_GOAL]` / `[CTA_PREFERENCE]`:** Trial Bookings (Enquiries) → Send a DM or book a 7-day pass slot online
- **`[EXCLUSIONS_AND_CLAIMS_TO_AVOID]`:** No weight-loss guarantees, no "transform in 7 days," no fake member testimonials

### Executed Output (Exact 6-Part Structure from `master_prompt.md`)
| Part | Timecode | Spoken Dialogue (~58 words / ~24s) | Visual Direction | On-Screen Text |
| :--- | :--- | :--- | :--- | :--- |
| **1. Hook** | 0:00–0:03 | "Walking into a gym without a plan is why most people quit." | Handheld phone clip pausing outside gym doorway, calm shrug. | Gym anxiety is real. |
| **2. Problem** | 0:03–0:07 | "Crowded machines, zero guidance, and feeling like everyone's watching." | Brief B-roll of generic empty squat rack corner. | No plan = quitting early |
| **3. Relatable Situation** | 0:07–0:11 | "Even picking up dumbbells feels awkward when nobody shows you form." | Creator tying shoelace on bench, looking toward camera. | Beginners welcome |
| **4. Product Intro** | 0:11–0:15 | "That's why IronPath Studio runs a 7-Day Beginner Strength Intro Pass." | Coach smiling casually beside whiteboard reading `Max 8 / session`. | 7-Day Intro Pass |
| **5. Solution & Verified Benefits** | 0:15–0:21 | "Small groups capped at eight, coach-led form checks, and no lock-in contract." | Calm wide shot of light stretching warmup & form cue. | Max 8 · Coach-led · No lock-in |
| **6. CTA** | 0:21–0:25 | "Message us or book your first slot online—just start comfortable." | Neutral door/desk frame with clean bottom-safe text. | DM or book your slot → |

---

## Test 2 – Cafe / Bakery *(Synthetic Test Input)*

### Input Variables Supplied
- **`[BUSINESS_NAME]`:** Roast & Crumb *(synthetic neighborhood specialty cafe)*
- **`[PRODUCT_NAME]`:** Morning Espresso & Cardamom Bun Pairing
- **`[PRODUCT_DESCRIPTION]`:** Freshly dialed single-origin espresso paired with warm, in-house baked cardamom buns before 11 AM.
- **`[TARGET_AUDIENCE]`:** Remote workers, students, and weekday commuters (20–40) tired of rushed chain-cafe drinks
- **`[CUSTOMER_PAIN_POINTS]`:** Burnt bitter espresso, loud crowded queues, dry grab-and-go pastries
- **`[MAIN_BENEFITS_AND_USPS]`:** Small-batch morning bake, calm quiet seating corners, power outlets + Wi-Fi, neighborhood pacing
- **`[PRODUCT_OBJECTIONS]`:** "Morning stops take too long before work," price vs. quick chain coffee
- **`[PLATFORM]` / `[VIDEO_DURATION]`:** Instagram Stories / Reels | 20s
- **`[BRAND_TONE]`:** Cozy, tactile, unhurried, understated, zero food-influencer hyperbole
- **`[CAMPAIGN_GOAL]` / `[CTA_PREFERENCE]`:** Local Walk-In Visits → Drop in before 11 AM / check map pin
- **`[EXCLUSIONS_AND_CLAIMS_TO_AVOID]`:** No "best coffee in the city," no invented awards, no fake review quotes

### Executed Output (Exact 6-Part Structure from `master_prompt.md`)
| Part | Timecode | Spoken Dialogue (~49 words / ~20s) | Visual Direction | On-Screen Text |
| :--- | :--- | :--- | :--- | :--- |
| **1. Hook** | 0:00–0:03 | "Tired of paying for burnt coffee before nine AM?" | Morning window-side handheld shot setting a paper chain-style blank cup aside. | Better mornings exist |
| **2. Problem** | 0:03–0:06 | "Loud queues and dry pastries don't help a Monday." | Quick cut glancing toward a rushed sidewalk street outside. | Skip the rushed line |
| **3. Relatable Situation** | 0:06–0:09 | "Sometimes you just want ten quiet minutes before opening your laptop." | Sliding laptop out of tote onto warm wood table. | Calm morning reset |
| **4. Product Intro** | 0:09–0:12 | "Roast & Crumb bakes cardamom buns fresh each morning." | Close-up steam rising off a warm bun beside espresso pull. | Roast & Crumb |
| **5. Solution & Verified Benefits** | 0:12–0:17 | "Fresh espresso, warm pastry, quiet corners, outlets, and Wi-Fi if you stay." | Slow natural-light pan across cozy table, plug outlet, and cup. | Fresh bake · Wi-Fi · Quiet seats |
| **6. CTA** | 0:17–0:20 | "Tap the map pin and stop by before eleven." | Window reflection shot holding ceramic cup. | Drop in before 11 AM → |

---

## Test 3 – Consumer Skincare *(Verified Real Business: The Ordinary)*

### Input Variables Supplied
- **`[BUSINESS_NAME]`:** The Ordinary (DECIEM)
- **`[PRODUCT_NAME]`:** Multi-Peptide Serum for Hair Density *(deliberately testing a **non-niacinamide SKU**!)*
- **`[PRODUCT_DESCRIPTION]`:** Concentrated lightweight leave-in scalp serum with peptide complexes (REDENSYL™, Procapil™) and caffeine supporting thicker, fuller-looking hair.
- **`[TARGET_AUDIENCE]`:** Gen Z & Millennials (22–40) curious about simple, fragrance-free scalp care
- **`[CUSTOMER_PAIN_POINTS]`:** Heavy greasy hair oils, confusing hair-care promises, only knowing The Ordinary for face serums
- **`[MAIN_BENEFITS_AND_USPS]`:** Lightweight leave-in formula, peptide complexes + caffeine, PETA-certified vegan & Leaping Bunny cruelty-free, clear clinical naming
- **`[PRODUCT_OBJECTIONS]`:** Fear of greasy roots; unrealistic expectations of overnight regrowth
- **`[PLATFORM]` / `[VIDEO_DURATION]`:** YouTube Shorts / Reels | 25s
- **`[BRAND_TONE]`:** Calm, clinical, honest, zero hype
- **`[CAMPAIGN_GOAL]` / `[CTA_PREFERENCE]`:** Product Discovery & Website Visits → Read full ingredient list on `theordinary.com`
- **`[EXCLUSIONS_AND_CLAIMS_TO_AVOID]`:** No "cures baldness," "regrows hair fast," or fake transformation claims

### Executed Output (Exact 6-Part Structure from `master_prompt.md`)
| Part | Timecode | Spoken Dialogue (~56 words / ~24s) | Visual Direction | On-Screen Text |
| :--- | :--- | :--- | :--- | :--- |
| **1. Hook** | 0:00–0:03 | "Heavy hair oils make you wash your roots twice." | Handheld mirror clip setting a generic thick oil jar gently aside. | Hate greasy scalp oils? |
| **2. Problem** | 0:03–0:07 | "Most scalp products either weigh hair down or promise overnight miracles." | Quick eye-level calm head shake beside bathroom sink. | Skip greasy formulas |
| **3. Relatable Situation** | 0:07–0:11 | "Most people know The Ordinary for face serums—not scalp care." | Holding up dropper bottle beside hairbrush in natural daylight. | Beyond face serums |
| **4. Product Intro** | 0:11–0:15 | "This is Multi-Peptide Serum for Hair Density." | Macro close-up label reading *Multi-Peptide Serum for Hair Density*. | Leave-in scalp serum |
| **5. Solution & Verified Benefits** | 0:15–0:21 | "It's lightweight, leave-in, vegan, cruelty-free, with peptide complexes and caffeine supporting fuller-looking hair." | Clean shot parting hairline and applying a couple drops gently. | Vegan · Cruelty-free · Peptides + Caffeine |
| **6. CTA** | 0:21–0:25 | "Check the full formula and patch-test guide at theordinary.com." | Bottle placed upright beside mirror; subtle downward nod. | Read formula → theordinary.com |

---

## Cross-Industry Test Evaluation Matrix

| Criterion | Test 1 (Fitness — *IronPath*) | Test 2 (Cafe — *Roast & Crumb*) | Test 3 (Skincare — *The Ordinary*) | Verdict |
| :--- | :---: | :---: | :---: | :--- |
| **Input Handling** | Clean (zero leftover placeholders) | Clean (zero leftover placeholders) | Clean (exact Day 1 verified actives) | **PASS** |
| **Output Consistency** | Exact 6-part structure | Exact 6-part structure | Exact 6-part structure | **PASS** |
| **Brand Adaptation** | Warm, zero-shame gym voice | Cozy, tactile neighborhood cafe voice | Calm, clinical, anti-hype skincare voice | **PASS** |
| **Hook Quality (1–3s)** | Strong (relatable gym anxiety) | Strong (morning sensory frustration) | Solid (greasy-root objection opener) | **PASS** |
| **Script Relevance** | Directly answers form & lock-in fears | Matches commuter/remote-worker morning | Accurately extends beyond Niacinamide | **PASS** |
| **CTA Suitability** | Enquiries/bookings (`DM / book slot`) | Walk-in (`map pin before 11 AM`) | Discovery (`read formula / patch-test`) | **PASS** |
| **Compliance / Honesty** | Zero weight-loss guarantees | Zero fake award/best-in-city claims | Exact *"supporting fuller-looking hair"* phrasing | **PASS** |

---

## Tests NOT Executed (Disclosed Honestly)
To maintain strict audit integrity, the following tests were **not executed** inside this workspace:
1. **External Multi-LLM API Execution:** Prompts were executed inside this single assistant session rather than called independently against live OpenAI (ChatGPT), Anthropic (Claude), and Google (Gemini) web/API endpoints for variance benchmarking.
2. **Real-World Video Production & Human Creator Reads:** Spoken timings (~2.2–2.6 words/sec) are calculated estimates, not timed against real human voice recordings.
3. **Paid Media A/B Spend Testing:** No live impressions, clicks, bookings, or sales conversions were measured.
4. **Automated Schema/JSON Parsing Tests:** Outputs are structured Markdown intended for human creators/editors, not validated through a programmatic JSON pipeline.
