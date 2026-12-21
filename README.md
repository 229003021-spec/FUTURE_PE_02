# AI-Powered UGC Ad Generator (Prompt Engineering System)

**Future Interns – Prompt Engineering Internship | Task 2: AI Content Marketing using UGC Ads**

A reusable, model-agnostic prompt engineering system and end-to-end UGC advertising campaign pack grounded in verified public research for **The Ordinary** (DECIEM / The Estée Lauder Companies).

---

## 1. Project Overview
This project demonstrates how structured prompt engineering transforms verified business research into authentic, conversion-focused, compliance-safe User-Generated Content (UGC) advertising assets—ready for short-form social media creators, paid social media buyers, and real marketing agencies. Every prompt module uses standardized placeholders so the system can be reused across any industry without rewriting core instructions.

## 2. Problem Statement
Most AI-generated advertisements fail in real social feeds because they sound like generic TV commercials—relying on robotic hype (*"game-changer," "miracle"*), fabricated customer testimonials, unverified performance claims, and copy-pasted scripts that ignore platform-specific UX (muted autoplay, tap-forward Stories, search-driven Shorts, UI safe zones). This project solves that gap with a **research-grounded, compliance-gated prompt pipeline**.

## 3. Project Objectives
- Conduct verified, source-backed research on a real consumer brand, clearly separating facts from strategic assumptions.
- Architect a modular, cross-LLM prompt system (ChatGPT, Claude, Gemini) adaptable across industries.
- Generate a full agency-style UGC content pack: hooks, shoot-ready scripts, platform adaptations, CTAs, captions, visual mockups, and an A/B testing plan.
- Enforce strict truthfulness and safety rules via a scored 100-point QA framework and forensic project audit.

## 4. Selected Business
- **Brand:** **The Ordinary** (parent company: **DECIEM Beauty Group Inc.**; fully acquired by **The Estée Lauder Companies Inc.** on May 31, 2024)
- **Category:** Skincare & Beauty Products
- **Tagline / Positioning:** *"Clinical Formulations with Integrity"* — ingredient-first naming, disclosed concentrations, accessible pricing, PETA-certified vegan, Leaping Bunny cruelty-free, and anti-pseudoscience transparency.
- **Representative SKUs Covered:** *Niacinamide 10% + Zinc 1%*, *Hyaluronic Acid 2% + B5*, *Natural Moisturizing Factors*, *UV Filters SPF 45 Serum*, *Squalane + Amino Acids Lip Balm*, and *Multi-Peptide Serum for Hair Density*.
- **Full Research:** See [`business_research/DAY_1_BUSINESS_RESEARCH.md`](business_research/DAY_1_BUSINESS_RESEARCH.md) (all factual claims distinguished from inferences).
- **Trademark Disclaimer:** *The Ordinary* is a trademark of DECIEM Beauty Group Inc. / The Estée Lauder Companies Inc. This is an independent, non-affiliated educational portfolio project.

## 5. Tools and Technologies
- **Prompt Engineering & LLMs:** Model-agnostic Markdown prompt modules engineered for **ChatGPT**, **Claude**, and **Gemini**.
- **AI Visual Concepting (Optional Storyboards):** Image/video prompt templates formatted for tools such as Midjourney, Flux, Nano Banana, Runway, Kling, Veo, or Sora (concept mockups only—live ads should use real product photography).
- **Documentation & Version Control:** Markdown + Git / GitHub portfolio structure.

## 6. Prompt Engineering Methodology
Every prompt module follows a standardized 7-part engineering architecture:
1. **Explicit Role & Objective** (persona + clear output boundary)
2. **Typed Input Variable Schema** (`[BUSINESS_NAME]`, `[PRODUCT_NAME]`, `[TARGET_AUDIENCE]`, `[PLATFORM]`, `[VIDEO_DURATION]`, `[BRAND_TONE]`, `[CAMPAIGN_GOAL]`, `[CTA_PREFERENCE]`, `[VERIFIED_FACTS]`, `[PRODUCT_OBJECTIONS]`, `[EXCLUSIONS_AND_CLAIMS_TO_AVOID]`)
3. **Behavioral & Pacing Constraints** (natural spoken cadence ~2.2–2.6 words/sec, 1–3s triple-layer hooks, banned cliché lists)
4. **Structured Output Contract** (tables, timecodes, safe-zone notes, copy-paste blocks)
5. **Anti-Fabrication & Safety Gates** (no invented testimonials, unverified stats, medical claims, or fake scarcity)
6. **Built-In Self-Check Log** (internal compliance verification before finalizing)
7. **Cross-Industry Reusability** (swappable variables with zero structural rewrite)

## 7. System Workflow
```text
Day 1: Verified Business Research (Facts vs. Assumptions)
          ↓
Day 2: Reusable Prompt System (Modules A–E + QA Rubric)
          ↓
Day 3: Content Generation (Hooks → 5 Scripts → Reels / Stories / Shorts / Paid Ads → CTAs → Captions → A/B Plan)
          ↓
Day 4: Strict Quality Audit → Apply Real Fixes → Visual UGC Mockups → Final Evaluation & GitHub Docs
```

## 8. Repository Structure

```text
FUTURE_PE_02/
├── app.py                               # Live Streamlit AI UGC Ad Generator app
├── requirements.txt                     # Minimal Python dependencies (streamlit, requests)
├── .gitignore                           # Blocks .env & .streamlit/secrets.toml from git
├── .streamlit/
│   ├── config.toml                      # Minimal light UI theme & server settings
│   └── secrets.toml.example             # Template for API keys (never commit real keys)
├── README.md
├── LICENSE
├── FINAL_PROJECT_EVALUATION.md
├── business_research/
│   └── DAY_1_BUSINESS_RESEARCH.md       # Day 1 verified brand research report
├── prompts/
│   ├── master_prompt.md                 # Module A – Master UGC Ad Prompt
│   ├── hook_generation.md               # Module B – Hook Generation Prompt
│   ├── script_generation.md             # Module C – UGC Script Prompt
│   ├── platform_adaptation.md           # Module D – Cross-Platform Adaptation Prompt
│   ├── cta_caption_generation.md        # Module E – CTA & Caption Prompt
│   └── quality_control.md               # Day 2 100-pt QC rubric & evaluator prompt
├── outputs/
│   ├── advertising_hooks.md             # 10 hooks across 5 categories
│   ├── ugc_ad_scripts.md                # 5 full creator-concept scripts + QA log
│   ├── instagram_reels.md               # 3 native Reels adaptations
│   ├── instagram_stories.md             # 2 multi-frame Stories sequences
│   ├── youtube_shorts.md                # 3 searchable Shorts adaptations
│   ├── paid_ad_variations.md            # 4 IG/FB Paid Ad edits (9:16 & 4:5)
│   ├── cta_variations.md                # 10 objective-matched CTAs
│   ├── social_media_captions.md         # 5 captions, 5 promo blurbs, hashtags & titles
│   └── ab_testing_strategy.md           # Top 3 hooks A/B/C testing matrix
├── mockups/
│   └── visual_ad_mockups.md             # 3 smartphone-authentic UGC mockups + AI prompts
└── documentation/
    ├── content_audit_and_corrections.md # Forensic Day 4 audit & applied fix log
    ├── functional_prompt_tests.md       # Day 5 3-industry prompt tests
    └── SUBMISSION_READINESS_AND_SHOWCASE.md # Final submission summary & social posts
```

## 9. Sample Generated Outputs
- **Problem-Based Hook (1–3s):** *"If your serum rolls off under sunscreen, stop blaming your SPF."* (`outputs/advertising_hooks.md`)
- **Curiosity-Based Hook (1–3s):** *"Read the front of this bottle—there's no fake skincare buzzword."* (`outputs/advertising_hooks.md`)
- **Paid Ad Copy (Retargeting):** *"Most Niacinamide pilling comes from using too much. See the 2-drop fix—and buy authorized to skip unauthorized fakes."* (`outputs/paid_ad_variations.md`)
- **Full Script Angles:** Problem & Solution, Relatable Everyday Storytelling Concept, Daylight Product Demo (*UV Filters SPF 45 Serum*), Common Objection (*Pilling Fix + Authorized Sellers*), and Multi-Category Discovery (*Lip Balm & Hair Density Serum*).

## 10. Quality Evaluation Methodology
Outputs are evaluated with **two aligned layers**:
- **Operational Draft QA (`prompts/quality_control.md`):** 100-point rubric + **5 automatic Hard-Fail Gates** (no fabricated testimonials, no unsupported claims/stats, mandatory safety framing, no defamation/fake urgency, no unfilled placeholders) + reusable **AI QA Evaluator Prompt** + **Prompt-Improvement Playbook**.
- **Final Day 4 Portfolio Audit (`FINAL_PROJECT_EVALUATION.md`):** Weighted 100-point review across *Authentic UGC Tone (20), Hook Effectiveness (15), Audience Relevance (15), Storytelling Quality (15), Conversion Intent (15), Platform Suitability (10), Brand Consistency (5), and Accuracy & Credibility (5)*.

## 11. Live Real-Time Streamlit App (Gemini / OpenAI / Claude)
This repository now includes an interactive Streamlit app (`app.py`) that loads `prompts/*.md` dynamically, injects your business details, and calls **Google Gemini, OpenAI, or Anthropic Claude** server-side using secrets/environment variables (**zero API keys are committed to GitHub**).

### Run Locally
```bash
pip install -r requirements.txt
# Optional: copy .streamlit/secrets.toml.example -> .streamlit/secrets.toml and add your key
streamlit run app.py
```

### Deploy Free on Streamlit Community Cloud
1. Go to https://share.streamlit.io and sign in with GitHub.
2. Click **Create app** → Repository: **`229003021-spec/FUTURE_PE_02`**, Branch: **`main`**, Main file path: **`app.py`**.
3. Open **Advanced settings → Secrets** and add one or more keys (never commit them to GitHub):
   ```toml
   GEMINI_API_KEY = "your-google-gemini-api-key"
   # OPENAI_API_KEY = "your-openai-api-key"
   # ANTHROPIC_API_KEY = "your-anthropic-api-key"
   ```
4. Click **Deploy!** *(Visitors can also use **Prompt-Only / Demo Mode** without any API key.)*

## 12. How to Reuse the Prompts (Any Business or Industry)
1. Gather **verified public facts** for your target business (products, real prices, USPs, safety notes, objections, official channels).
2. Open any prompt module inside `prompts/` (`master_prompt.md`, `hook_generation.md`, `script_generation.md`, `platform_adaptation.md`, or `cta_caption_generation.md`).
3. Replace every `[BRACKETED_PLACEHOLDER]` with your business's verified facts (delete the pre-filled *The Ordinary* example block).
4. Run the prompt in **ChatGPT, Claude, or Gemini**.
5. Paste the generated output into a **fresh chat** using the evaluator prompt inside `prompts/quality_control.md`. Fix any dimension scoring low or triggering a Hard-Fail Gate before publishing.

## 13. Limitations
- **No Live Ad Spend or Conversion Data:** Performance predictions and A/B test setups are structured *hypotheses*, not proven ROAS/CTR/CPA results.
- **Concept Mockups Only:** No real smartphone video footage was recorded; scripts are creator concepts rather than verified customer testimonials.
- **Pricing Volatility:** Indicative retail prices vary by market, currency, taxes, and promotions and must be re-verified before publishing live ads.
- **Catalog Coverage:** Current Day 3 scripts concentrate heavily on *Niacinamide 10% + Zinc 1%* and *UV Filters SPF 45 Serum* rather than the full DECIEM catalog.

## 14. Future Improvements
- Shoot live smartphone creator versions of the 3 visual mockups and benchmark real **3s Hook Rate, Hold Rate, CTR, and CPA**.
- Expand creative assets to *Glycolic Acid 7% Exfoliating Toner*, *Retinol in Squalane*, *AHA 30% + BHA 2% Peeling Solution* (with strict safety framing), and deeper multi-category coverage (*Lip Balm* / *Hair Density*).
- Add localized language variants (e.g., Hinglish / Hindi for Indian Reels campaigns) and JSON-formatted prompt outputs for automated agency pipelines.

## 15. Conclusion
This repository delivers a practical, transparent, agency-grade workflow for turning verified business research into authentic UGC advertising assets—prioritizing **consumer trust, factual accuracy, platform-native structure, and systematic iteration** over generic promotional AI copy.

## 16. License
Released under the [MIT License](LICENSE).
