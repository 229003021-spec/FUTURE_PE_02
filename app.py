"""
AI-Powered UGC Ad Generator (Real-Time Streamlit App)
Future Interns - Prompt Engineering Internship | Task 2

Reads the reusable prompt templates from `prompts/` directly, injects user inputs,
and calls Google Gemini, OpenAI, or Anthropic Claude server-side using secrets /
environment variables (never hardcoding API keys).
"""

from __future__ import annotations

import os
import re
import time
from pathlib import Path
from typing import Dict, Optional, Tuple

import requests
import streamlit as st

ROOT_DIR = Path(__file__).resolve().parent
PROMPTS_DIR = ROOT_DIR / "prompts"

st.set_page_config(
    page_title="AI UGC Ad Generator | Prompt Engineering System",
    page_icon="🎬",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ---------------------------------------------------------------------------
# Subtle minimal styling inspired by clinical editorial design
# ---------------------------------------------------------------------------
st.markdown(
    """
    <style>
        .block-container { padding-top: 1.6rem; padding-bottom: 2.5rem; max-width: 1180px; }
        .badge-ok {
            display: inline-block; padding: 0.2rem 0.55rem; border-radius: 6px;
            background: #E8F5E9; color: #1B5E20; font-size: 0.8rem; font-weight: 600;
        }
        .badge-warn {
            display: inline-block; padding: 0.2rem 0.55rem; border-radius: 6px;
            background: #FFF8E1; color: #8D6E00; font-size: 0.8rem; font-weight: 600;
        }
        .badge-fail {
            display: inline-block; padding: 0.2rem 0.55rem; border-radius: 6px;
            background: #FFEBEE; color: #B71C1C; font-size: 0.8rem; font-weight: 600;
        }
        .small-muted { color: #5f6368; font-size: 0.85rem; }
    </style>
    """,
    unsafe_allow_html=True,
)

# ---------------------------------------------------------------------------
# Presets (verified Day 1 data + clearly labeled Day 5 synthetic demos)
# ---------------------------------------------------------------------------
PRESETS: Dict[str, Dict[str, str]] = {
    "The Ordinary – Niacinamide 10% + Zinc 1% (Verified)": {
        "business_name": "The Ordinary (by DECIEM / The Estée Lauder Companies)",
        "product_name": "Niacinamide 10% + Zinc 1% (30 ml)",
        "product_description": (
            "Water-based targeted serum named directly after its active ingredients and concentrations, "
            "formulated to help manage excess oil/sebum appearance and the look of blemishes and congestion."
        ),
        "target_audience": (
            "Budget-conscious Gen Z (approx. 18–26), ingredient-savvy Millennials (approx. 27–40), "
            "and first-time skincare users who prefer simple, fragrance-free, gender-neutral bottles."
        ),
        "pain_points": (
            "Oily T-zone and blemish-prone frustration; overpaying for fragranced prestige skincare with "
            "vague claims; confusion over chemistry-style ingredient names; pilling under sunscreen/makeup."
        ),
        "benefits_usps": (
            "Active-first naming (10% Niacinamide + 1% Zinc); accessible budget pricing (~$6–$7 USD / ~₹600 INR — "
            "verify live local price); PETA-certified vegan & Leaping Bunny cruelty-free; free online Regimen Builder "
            "(Prep → Treat → Seal); no celebrity endorsement markup."
        ),
        "objections": (
            "Pilling or tacky finish when over-applied or rubbed under SPF; beginner layering confusion; "
            "counterfeit risks from unauthorized third-party sellers."
        ),
        "platform": "Instagram Reels",
        "duration": "30 seconds",
        "tone": "Calm, direct, transparent, practical, slightly conversational, zero hype.",
        "campaign_goal": "Consideration & Authorized-Store Traffic",
        "cta_preference": "Invite viewers to check the official Regimen Builder or authorized stockists.",
        "verified_facts": (
            "Patch test 24 hours on upper forearm before facial use; introduce one new product at a time; "
            "use 2–3 drops patted gently (not rubbed) and wait ~1 min before moisturizer/SPF to reduce pilling. "
            "Authorized channels include theordinary.com, Sephora, Ulta, Amazon U.S./U.K. Premium Beauty, Tmall, "
            "and regional India partners (Nykaa, Sephora India, Tira, Myntra)."
        ),
        "exclusions": (
            "Do NOT claim it cures acne, erases pores, or gives overnight results. Do NOT invent fake "
            "before/after testimonials, coupon codes, or unverified sales-velocity numbers. Do NOT bash competitors."
        ),
    },
    "The Ordinary – UV Filters SPF 45 Serum (Verified)": {
        "business_name": "The Ordinary (by DECIEM / The Estée Lauder Companies)",
        "product_name": "UV Filters SPF 45 Serum (60 ml)",
        "product_description": (
            "Lightweight, serum-textured broad-spectrum SPF 45 chemical sunscreen with a ceramide-supporting "
            "blend (phospholipids and sphingolipids) for a zero-white-cast finish."
        ),
        "target_audience": (
            "Gen Z & Millennials (18–40) who skip daily sunscreen because of chalky white cast, "
            "heaviness, or greasy residue."
        ),
        "pain_points": (
            "Unwanted white cast on medium-to-deep skin tones; heavy, greasy sunscreen texture; "
            "makeup/skincare pilling; skipping daily SPF."
        ),
        "benefits_usps": (
            "Lightweight fluid serum texture; chemical broad-spectrum SPF 45; zero white cast; "
            "ceramide-supporting blend; $19.00 USD (60 ml) on theordinary.com (verify local pricing)."
        ),
        "objections": (
            "Skepticism that SPF really leaves zero white cast; wanting to see real daylight texture first."
        ),
        "platform": "Instagram Reels",
        "duration": "25 seconds",
        "tone": "Calm, honest, plain-English, zero beauty-filter hype.",
        "campaign_goal": "Product Discovery & Website Visits",
        "cta_preference": "See the full filter and ingredient breakdown on theordinary.com.",
        "verified_facts": (
            "60 ml retails at $19.00 USD on theordinary.com at time of Day 1 research (verify live local price). "
            "Patch test new products 24 hours on forearm before facial use."
        ),
        "exclusions": (
            "No beauty filters in visuals, no medical guarantees, no fabricated testimonials or invented discounts."
        ),
    },
    "IronPath Studio – Fitness Intro Pass (Demo Input)": {
        "business_name": "IronPath Studio (synthetic demo business)",
        "product_name": "7-Day Beginner Strength Intro Pass",
        "product_description": (
            "Guided small-group intro sessions focusing on basic dumbbell/barbell form, mobility warmups, "
            "and zero-pressure onboarding."
        ),
        "target_audience": "Working adults (24–38) intimidated by crowded commercial gyms.",
        "pain_points": "Gym anxiety, not knowing what exercises to do, quitting memberships after two weeks.",
        "benefits_usps": "Max 8 people per coach, form checks every session, no long-term lock-in on intro pass.",
        "objections": "Feeling too out of shape to start; fear of pushy gym sales tours.",
        "platform": "Instagram Reels",
        "duration": "25 seconds",
        "tone": "Warm, calm, grounded, encouraging, zero drill-sergeant hype.",
        "campaign_goal": "Trial Bookings / Enquiries",
        "cta_preference": "Send a DM or book a 7-day pass slot online.",
        "verified_facts": "Synthetic demo input for testing cross-industry prompt reuse.",
        "exclusions": "No weight-loss guarantees, no 'transform in 7 days', no fake member testimonials.",
    },
    "Roast & Crumb – Specialty Cafe (Demo Input)": {
        "business_name": "Roast & Crumb (synthetic demo business)",
        "product_name": "Morning Espresso & Cardamom Bun Pairing",
        "product_description": (
            "Freshly dialed single-origin espresso paired with warm, in-house baked cardamom buns before 11 AM."
        ),
        "target_audience": "Remote workers, students, and weekday commuters (20–40) tired of rushed chain cafes.",
        "pain_points": "Bitter burnt espresso, loud crowded queues, dry grab-and-go pastries.",
        "benefits_usps": "Small-batch morning bake, calm quiet seating corners, outlets + Wi-Fi.",
        "objections": "Morning stops taking too long before work; price vs. quick chain coffee.",
        "platform": "Instagram Stories",
        "duration": "20 seconds",
        "tone": "Cozy, tactile, unhurried, understated, zero food-influencer hyperbole.",
        "campaign_goal": "Local Walk-In Visits",
        "cta_preference": "Tap the map pin and drop in before 11 AM.",
        "verified_facts": "Synthetic demo input for testing cross-industry prompt reuse.",
        "exclusions": "No 'best coffee in the city', no invented awards, no fake review quotes.",
    },
    "Blank / Custom Business": {
        "business_name": "",
        "product_name": "",
        "product_description": "",
        "target_audience": "",
        "pain_points": "",
        "benefits_usps": "",
        "objections": "",
        "platform": "Instagram Reels",
        "duration": "30 seconds",
        "tone": "Natural, conversational, transparent, anti-hype.",
        "campaign_goal": "Consideration & Website Visits",
        "cta_preference": "Visit the official website to learn more.",
        "verified_facts": "",
        "exclusions": "No fabricated testimonials, unverified statistics, fake urgency, or medical claims.",
    },
}

MODULES = {
    "Module A – Master UGC Ad": "master_prompt.md",
    "Module B – 10–15 Hooks": "hook_generation.md",
    "Module C – Full UGC Scripts (3–5)": "script_generation.md",
    "Module D – Platform Adaptation": "platform_adaptation.md",
    "Module E – CTAs & Captions": "cta_caption_generation.md",
}

PROVIDERS = {
    "Google Gemini": {
        "env_key": "GEMINI_API_KEY",
        "model_env": "GEMINI_MODEL",
        "default_model": "gemini-flash-latest",
    },
    "OpenAI": {
        "env_key": "OPENAI_API_KEY",
        "model_env": "OPENAI_MODEL",
        "default_model": "gpt-4o-mini",
    },
    "Anthropic Claude": {
        "env_key": "ANTHROPIC_API_KEY",
        "model_env": "ANTHROPIC_MODEL",
        "default_model": "claude-sonnet-4-20250514",
    },
    "Prompt-Only / Demo Mode (No Key Needed)": {
        "env_key": "",
        "model_env": "",
        "default_model": "",
    },
}


# ---------------------------------------------------------------------------
# Helpers: secrets lookup, prompt template extraction, and REST LLM calls
# ---------------------------------------------------------------------------
def get_secret(name: str) -> str:
    """Safely read a secret from st.secrets first, then os.environ."""
    if not name:
        return ""
    try:
        if name in st.secrets:
            val = str(st.secrets[name]).strip().strip('"').strip("'")
            if val:
                return val
    except Exception:
        # No secrets.toml configured locally — fall through to env vars
        pass
    return os.getenv(name, "").strip().strip('"').strip("'")


def extract_prompt_template(filename: str) -> str:
    """Extract the main fenced ```markdown prompt template from a Day 2 file."""
    path = PROMPTS_DIR / filename
    if not path.exists():
        return f"Template file not found: prompts/{filename}"
    raw = path.read_text(encoding="utf-8")
    # Match the first ```markdown ... ``` block inside "## Copy-Paste Prompt Template" or evaluator section
    blocks = re.findall(r"```markdown\s*(.*?)```", raw, flags=re.DOTALL)
    if blocks:
        return blocks[0].strip()
    return raw.strip()


def compile_prompt(template: str, values: Dict[str, str], extra: Optional[Dict[str, str]] = None) -> str:
    """Replace standardized [PLACEHOLDER] tokens inside any Day 2 prompt module."""
    mapping = {
        "[BUSINESS_NAME]": values.get("business_name") or "[Not provided — do not invent]",
        "[PRODUCT_NAME]": values.get("product_name") or "[Not provided — do not invent]",
        "[PRODUCT_DESCRIPTION]": values.get("product_description") or "[Not provided — do not invent]",
        "[TARGET_AUDIENCE]": values.get("target_audience") or "[Not provided]",
        "[CUSTOMER_PAIN_POINTS]": values.get("pain_points") or "[Not provided]",
        "[MAIN_BENEFITS_AND_USPS]": values.get("benefits_usps") or "[Not provided]",
        "[PRODUCT_OBJECTIONS]": values.get("objections") or "[None specified]",
        "[PLATFORM]": values.get("platform") or "Instagram Reels",
        "[VIDEO_DURATION]": values.get("duration") or "30 seconds",
        "[BRAND_TONE]": values.get("tone") or "Natural, transparent, anti-hype",
        "[CAMPAIGN_GOAL]": values.get("campaign_goal") or "Consideration",
        "[CTA_PREFERENCE]": values.get("cta_preference") or "Learn more on the official site",
        "[VERIFIED_FACTS]": values.get("verified_facts") or "[No additional verified facts supplied]",
        "[EXCLUSIONS_AND_CLAIMS_TO_AVOID]": values.get("exclusions") or "No fabricated testimonials or unsupported claims.",
    }
    if extra:
        mapping.update(extra)

    compiled = template
    for key, val in mapping.items():
        compiled = compiled.replace(key, val)
    return compiled


def _list_gemini_models(api_key: str) -> list[str]:
    """Fetch available Gemini generateContent model IDs for this key."""
    try:
        r = requests.get(
            "https://generativelanguage.googleapis.com/v1beta/models",
            headers={"x-goog-api-key": api_key},
            timeout=15,
        )
        if r.status_code != 200:
            return []
        models = r.json().get("models", [])
        usable = []
        for m in models:
            if "generateContent" in m.get("supportedGenerationMethods", []):
                name = m.get("name", "").replace("models/", "")
                if name.startswith("gemini"):
                    usable.append(name)
        return usable
    except Exception:
        return []


def call_llm(provider: str, api_key: str, model: str, prompt: str, temperature: float = 0.65) -> Tuple[bool, str]:
    """Call Gemini, OpenAI, or Anthropic REST API cleanly on the server side."""
    api_key = api_key.strip().strip('"').strip("'")
    if not api_key:
        return False, "No API key provided for this provider."

    try:
        if provider == "Google Gemini":
            payload = {
                "contents": [{"parts": [{"text": prompt}]}],
                "generationConfig": {"temperature": temperature},
            }
            headers = {
                "Content-Type": "application/json",
                "x-goog-api-key": api_key,
            }
            url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"
            resp = requests.post(url, headers=headers, json=payload, timeout=60)

            # Retry once briefly on transient overload (503/429), then try fallback models on 404/503/429
            if resp.status_code in (503, 429):
                time.sleep(2)
                resp = requests.post(url, headers=headers, json=payload, timeout=60)

            if resp.status_code in (404, 503, 429):
                available = _list_gemini_models(api_key)
                candidates = [
                    m for m in ("gemini-flash-lite-latest", "gemini-flash-latest", "gemini-pro-latest")
                    if m in available and m != model
                ]
                candidates += [m for m in available if "flash" in m and m != model and m not in candidates]
                for fb_model in candidates[:2]:
                    fb_url = f"https://generativelanguage.googleapis.com/v1beta/models/{fb_model}:generateContent"
                    fb_resp = requests.post(fb_url, headers=headers, json=payload, timeout=60)
                    resp = fb_resp
                    if resp.status_code == 200:
                        break
                if resp.status_code == 404:
                    sample_list = ", ".join(f"`{m}`" for m in available[:8]) or "none returned"
                    return (
                        False,
                        f"Gemini model `{model}` returned 404 (not found / deprecated). "
                        f"Available models for this key: {sample_list}",
                    )

            if resp.status_code != 200:
                hint = ""
                if "API_KEY_INVALID" in resp.text:
                    hint = (
                        "\n\nTip: If you just created a new `AQ.` authorization key in Google AI Studio, "
                        "wait ~60 seconds for activation, confirm no extra quotes/spaces, and verify the "
                        "**Generative Language API** is enabled on the linked Google Cloud project."
                    )
                return False, f"Gemini API error ({resp.status_code}): {resp.text[:400]}{hint}"
            data = resp.json()
            candidates = data.get("candidates", [])
            if not candidates:
                return False, "Gemini returned no candidates (possible safety block)."
            parts = candidates[0].get("content", {}).get("parts", [])
            return True, "".join(p.get("text", "") for p in parts).strip()

        if provider == "OpenAI":
            resp = requests.post(
                "https://api.openai.com/v1/chat/completions",
                headers={
                    "Authorization": f"Bearer {api_key}",
                    "Content-Type": "application/json",
                },
                json={
                    "model": model,
                    "messages": [{"role": "user", "content": prompt}],
                    "temperature": temperature,
                },
                timeout=60,
            )
            if resp.status_code != 200:
                return False, f"OpenAI API error ({resp.status_code}): {resp.text[:400]}"
            data = resp.json()
            return True, data["choices"][0]["message"]["content"].strip()

        if provider == "Anthropic Claude":
            resp = requests.post(
                "https://api.anthropic.com/v1/messages",
                headers={
                    "x-api-key": api_key,
                    "anthropic-version": "2023-06-01",
                    "Content-Type": "application/json",
                },
                json={
                    "model": model,
                    "max_tokens": 3000,
                    "temperature": temperature,
                    "messages": [{"role": "user", "content": prompt}],
                },
                timeout=60,
            )
            if resp.status_code != 200:
                return False, f"Anthropic API error ({resp.status_code}): {resp.text[:400]}"
            data = resp.json()
            blocks = data.get("content", [])
            return True, "".join(b.get("text", "") for b in blocks if b.get("type") == "text").strip()

        return False, "Select a live LLM provider (Gemini, OpenAI, or Claude) in the sidebar."

    except requests.Timeout:
        return False, "Request timed out after 60 seconds. Try again or shorten the requested output count."
    except requests.RequestException as exc:
        return False, f"Network error: {exc}"
    except (KeyError, IndexError, ValueError) as exc:
        return False, f"Unexpected API response format: {exc}"


# ---------------------------------------------------------------------------
# Sidebar: provider, secure key handling, preset loader
# ---------------------------------------------------------------------------
with st.sidebar:
    st.title("⚙️ AI Engine")
    provider_name = st.selectbox("LLM Provider", list(PROVIDERS.keys()), index=0)
    provider_cfg = PROVIDERS[provider_name]

    env_api_key = get_secret(provider_cfg["env_key"])
    session_api_key = ""
    model_name = provider_cfg["default_model"]

    if provider_name != "Prompt-Only / Demo Mode (No Key Needed)":
        env_model = get_secret(provider_cfg["model_env"])
        model_name = st.text_input("Model Name", value=env_model or provider_cfg["default_model"])
        if env_api_key:
            st.markdown('<span class="badge-ok">✓ Server key loaded from secrets/env</span>', unsafe_allow_html=True)
            st.caption(f"Using `{provider_cfg['env_key']}` securely on the server.")
        else:
            st.markdown('<span class="badge-warn">No server key configured</span>', unsafe_allow_html=True)
            session_api_key = st.text_input(
                f"Optional session {provider_name} key",
                type="password",
                help="Stored only in this browser session's memory. Never logged or saved to GitHub.",
            )
        temperature = st.slider("Creativity (Temperature)", 0.1, 1.0, 0.65, 0.05)
    else:
        st.info("Prompt-Only mode compiles copy-ready prompts for ChatGPT, Claude, or Gemini without an API key.")
        temperature = 0.65

    active_api_key = env_api_key or session_api_key

    st.divider()
    st.subheader("📦 Load Example Preset")
    preset_choice = st.selectbox("Choose business preset", list(PRESETS.keys()), index=0)
    preset = PRESETS[preset_choice]

    st.divider()
    st.caption(
        "Built for **Future Interns – Task 2**. Zero API keys are committed to this repo. "
        "Add keys via Streamlit Secrets or environment variables."
    )

# ---------------------------------------------------------------------------
# Header
# ---------------------------------------------------------------------------
st.title("🎬 AI-Powered UGC Ad Generator")
st.markdown(
    "Research-grounded, compliance-gated prompt engineering system generating authentic UGC ads "
    "across **Google Gemini, OpenAI, and Anthropic Claude**—or copy-ready prompts with no API key."
)

tab_gen, tab_qa, tab_library, tab_prompts = st.tabs(
    ["🚀 Generate Ad", "✅ 100-Pt QA Audit", "📂 Case Study Library", "🧩 Prompt Templates"]
)

# ---------------------------------------------------------------------------
# Tab 1: Live UGC Ad Generator
# ---------------------------------------------------------------------------
with tab_gen:
    platform_options = ["Instagram Reels", "Instagram Stories", "YouTube Shorts", "Instagram/Facebook Paid Ads", "TikTok"]
    duration_options = ["15 seconds", "20 seconds", "25 seconds", "30 seconds", "35 seconds", "45 seconds"]
    default_plat_idx = platform_options.index(preset["platform"]) if preset["platform"] in platform_options else 0
    default_dur_idx = duration_options.index(preset["duration"]) if preset["duration"] in duration_options else 3

    col_mod, col_plat, col_dur = st.columns([2, 1.2, 1])
    with col_mod:
        selected_module_label = st.selectbox("Prompt Module", list(MODULES.keys()), index=0)
    with col_plat:
        platform = st.selectbox(
            "Advertising Platform",
            platform_options,
            index=default_plat_idx,
            key=f"pl_{preset_choice}",
        )
    with col_dur:
        duration = st.selectbox(
            "Video Duration",
            duration_options,
            index=default_dur_idx,
            key=f"du_{preset_choice}",
        )

    c1, c2 = st.columns(2)
    with c1:
        business_name = st.text_input("Business Name", value=preset["business_name"], key=f"bn_{preset_choice}")
        product_name = st.text_input("Product / Service Name", value=preset["product_name"], key=f"pn_{preset_choice}")
        product_description = st.text_area(
            "Product Description", value=preset["product_description"], height=85, key=f"pd_{preset_choice}"
        )
        target_audience = st.text_area(
            "Target Audience", value=preset["target_audience"], height=75, key=f"ta_{preset_choice}"
        )
        pain_points = st.text_area(
            "Customer Pain Points", value=preset["pain_points"], height=85, key=f"pp_{preset_choice}"
        )

    with c2:
        benefits_usps = st.text_area(
            "Main Benefits & Verified USPs", value=preset["benefits_usps"], height=85, key=f"bu_{preset_choice}"
        )
        objections = st.text_area(
            "Common Objections / Friction Points", value=preset["objections"], height=75, key=f"ob_{preset_choice}"
        )
        tone = st.text_input("Preferred Brand Tone", value=preset["tone"], key=f"tn_{preset_choice}")
        campaign_goal = st.text_input("Campaign Objective", value=preset["campaign_goal"], key=f"cg_{preset_choice}")
        cta_preference = st.text_input("CTA Preference", value=preset["cta_preference"], key=f"ct_{preset_choice}")

    with st.expander("🛡️ Verified Facts, Safety Notes & Compliance Guardrails", expanded=False):
        verified_facts = st.text_area(
            "Verified Facts / Safety Notes / Official Channels",
            value=preset["verified_facts"],
            height=90,
            key=f"vf_{preset_choice}",
        )
        exclusions = st.text_area(
            "Forbidden Claims & Exclusions",
            value=preset["exclusions"],
            height=75,
            key=f"ex_{preset_choice}",
        )

    extra_vars: Dict[str, str] = {}
    if selected_module_label == "Module B – 10–15 Hooks":
        hook_count = st.slider("Number of Hooks", 10, 15, 10)
        extra_vars["[HOOK_COUNT]"] = str(hook_count)
    elif selected_module_label == "Module C – Full UGC Scripts (3–5)":
        script_count = st.slider("Number of Scripts", 3, 5, 3)
        extra_vars["[SCRIPT_COUNT]"] = str(script_count)
        extra_vars["[SELECTED_HOOKS]"] = st.text_area("Optional Selected Hooks (leave blank for fresh hooks)", height=65)
    elif selected_module_label == "Module D – Platform Adaptation":
        extra_vars["[SOURCE_AD_SCRIPT]"] = st.text_area(
            "Source Ad / Script to Adapt",
            value=st.session_state.get("last_output", ""),
            height=140,
            placeholder="Paste an existing script or generate one in Module A / C first...",
        )
        extra_vars["[FUNNEL_STAGE]"] = st.selectbox("Funnel Stage", ["Cold", "Warm", "Retargeting"], index=1)
    elif selected_module_label == "Module E – CTAs & Captions":
        extra_vars["[TARGET_GEOGRAPHY]"] = st.text_input("Target Geography / Language", value="Global English")

    form_values = {
        "business_name": business_name,
        "product_name": product_name,
        "product_description": product_description,
        "target_audience": target_audience,
        "pain_points": pain_points,
        "benefits_usps": benefits_usps,
        "objections": objections,
        "platform": platform,
        "duration": duration,
        "tone": tone,
        "campaign_goal": campaign_goal,
        "cta_preference": cta_preference,
        "verified_facts": verified_facts,
        "exclusions": exclusions,
    }

    template_text = extract_prompt_template(MODULES[selected_module_label])
    compiled_prompt = compile_prompt(template_text, form_values, extra_vars)

    with st.expander("🔍 Preview Compiled Prompt (copy into any LLM anytime)", expanded=False):
        st.code(compiled_prompt, language="markdown")

    b_gen, b_copy = st.columns([1.4, 1])
    with b_gen:
        run_clicked = st.button("✨ Generate UGC Content", type="primary", use_container_width=True)
    with b_copy:
        st.download_button(
            "⬇️ Download Compiled Prompt (.md)",
            data=compiled_prompt,
            file_name="compiled_ugc_prompt.md",
            mime="text/markdown",
            use_container_width=True,
        )

    if run_clicked:
        if not business_name.strip() or not product_name.strip():
            st.warning("Please enter at least a **Business Name** and **Product / Service Name**.")
        elif provider_name == "Prompt-Only / Demo Mode (No Key Needed)" or not active_api_key:
            st.info(
                "No live API key is active yet. Expand **Preview Compiled Prompt** above to copy/download it "
                "for ChatGPT, Claude, or Gemini—or add a key in the sidebar / Streamlit Secrets for instant generation."
            )
        else:
            with st.spinner(f"Calling {provider_name} ({model_name})..."):
                ok, result = call_llm(provider_name, active_api_key, model_name, compiled_prompt, temperature)
            if ok:
                st.session_state["last_output"] = result
                st.session_state["last_context"] = form_values
                st.success("Generation complete! Scroll down to review, download, or send directly to the QA Audit tab.")
            else:
                st.error(result)

    if "last_output" in st.session_state:
        st.divider()
        st.subheader("Generated Output")
        st.markdown(st.session_state["last_output"])
        st.download_button(
            "⬇️ Download Generated Output (.md)",
            data=st.session_state["last_output"],
            file_name="generated_ugc_output.md",
            mime="text/markdown",
        )

# ---------------------------------------------------------------------------
# Tab 2: 100-Point QA Audit (AI Evaluator + Interactive Rubric Calculator)
# ---------------------------------------------------------------------------
with tab_qa:
    st.subheader("Independent 100-Point Quality Control")
    sub_ai, sub_calc = st.tabs(["🤖 AI Evaluator Audit", "🧮 Manual Rubric Calculator"])

    with sub_ai:
        st.caption(
            "Runs the strict evaluator prompt from `prompts/quality_control.md` against any generated draft "
            "and verified business facts."
        )
        candidate_draft = st.text_area(
            "Candidate UGC Ad / Script to Audit",
            value=st.session_state.get("last_output", ""),
            height=200,
            placeholder="Generate content in Tab 1 or paste any UGC script here...",
        )
        ctx = st.session_state.get("last_context", form_values)
        eval_template = extract_prompt_template("quality_control.md")
        eval_prompt = compile_prompt(
            eval_template,
            ctx,
            {
                "[VERIFIED_RESEARCH_INPUT]": ctx.get("verified_facts", "") + "\n" + ctx.get("benefits_usps", ""),
                "[GENERATED_AD_CONTENT]": candidate_draft or "[Paste candidate ad here]",
            },
        )
        if st.button("🧪 Run AI QA Audit", type="primary"):
            if not candidate_draft.strip():
                st.warning("Paste or generate a draft advertisement first.")
            elif provider_name == "Prompt-Only / Demo Mode (No Key Needed)" or not active_api_key:
                st.info("Add an API key in the sidebar / Streamlit Secrets to run the AI auditor live, or copy the prompt below.")
                st.code(eval_prompt, language="markdown")
            else:
                with st.spinner("Auditing draft against 100-pt rubric & Hard-Fail Gates..."):
                    ok, audit_result = call_llm(provider_name, active_api_key, model_name, eval_prompt, temperature=0.2)
                if ok:
                    st.markdown(audit_result)
                    st.download_button("⬇️ Download QA Audit (.md)", audit_result, "qa_audit.md", "text/markdown")
                else:
                    st.error(audit_result)

    with sub_calc:
        st.caption("Score any UGC ad manually using the Day 4 weighted 100-point rubric + 5 Hard-Fail Gates.")
        rc1, rc2 = st.columns(2)
        with rc1:
            s_auth = st.slider("Authentic UGC tone (0–20)", 0, 20, 16)
            s_hook = st.slider("Hook effectiveness (0–15)", 0, 15, 13)
            s_rel = st.slider("Audience relevance (0–15)", 0, 15, 13)
            s_story = st.slider("Storytelling quality (0–15)", 0, 15, 12)
        with rc2:
            s_conv = st.slider("Conversion intent (0–15)", 0, 15, 13)
            s_plat = st.slider("Platform suitability (0–10)", 0, 10, 9)
            s_brand = st.slider("Brand consistency (0–5)", 0, 5, 4)
            s_acc = st.slider("Accuracy & credibility (0–5)", 0, 5, 4)

        total = s_auth + s_hook + s_rel + s_story + s_conv + s_plat + s_brand + s_acc

        st.markdown("**Hard-Fail Compliance Gates** (check any violation triggered):")
        hf1 = st.checkbox("HF-1: Fabricated testimonial or fake personal outcome story")
        hf2 = st.checkbox("HF-2: Unsupported medical, performance, or statistical claim")
        hf3 = st.checkbox("HF-3: Missing required safety / usage caveat")
        hf4 = st.checkbox("HF-4: Competitor defamation, fake discount, or false urgency")
        hf5 = st.checkbox("HF-5: Unfilled `[PLACEHOLDERS]` or prompt leakage")
        any_hf = any([hf1, hf2, hf3, hf4, hf5])

        st.divider()
        m1, m2 = st.columns([1, 2])
        m1.metric("Total Score", f"{total} / 100")
        if any_hf:
            m2.markdown('<span class="badge-fail">🔴 REJECT — Hard-Fail Gate Triggered</span>', unsafe_allow_html=True)
        elif total >= 90:
            m2.markdown('<span class="badge-ok">✅ APPROVE FOR PRODUCTION (90–100)</span>', unsafe_allow_html=True)
        elif total >= 75:
            m2.markdown('<span class="badge-warn">🟡 MINOR POLISH (75–89)</span>', unsafe_allow_html=True)
        elif total >= 60:
            m2.markdown('<span class="badge-warn">🟠 REVISE & RE-SCORE (60–74)</span>', unsafe_allow_html=True)
        else:
            m2.markdown('<span class="badge-fail">🔴 REJECT & REGENERATE (&lt; 60)</span>', unsafe_allow_html=True)

# ---------------------------------------------------------------------------
# Tab 3: Browse Real Repo Case Study Files (The Ordinary)
# ---------------------------------------------------------------------------
with tab_library:
    st.subheader("The Ordinary — Complete Verified Case Study Library")
    library_files = {
        "Day 1 – Business Research": ROOT_DIR / "business_research" / "DAY_1_BUSINESS_RESEARCH.md",
        "Day 3 – 10 Advertising Hooks": ROOT_DIR / "outputs" / "advertising_hooks.md",
        "Day 3 – 5 Full UGC Scripts": ROOT_DIR / "outputs" / "ugc_ad_scripts.md",
        "Day 3 – Instagram Reels": ROOT_DIR / "outputs" / "instagram_reels.md",
        "Day 3 – Instagram Stories": ROOT_DIR / "outputs" / "instagram_stories.md",
        "Day 3 – YouTube Shorts": ROOT_DIR / "outputs" / "youtube_shorts.md",
        "Day 3 – IG/FB Paid Ads": ROOT_DIR / "outputs" / "paid_ad_variations.md",
        "Day 3 – 10 CTAs": ROOT_DIR / "outputs" / "cta_variations.md",
        "Day 3 – Captions & Hashtags": ROOT_DIR / "outputs" / "social_media_captions.md",
        "Day 3 – A/B Testing Strategy": ROOT_DIR / "outputs" / "ab_testing_strategy.md",
        "Day 4 – Visual Mockups & AI Prompts": ROOT_DIR / "mockups" / "visual_ad_mockups.md",
        "Day 4 – Forensic Audit Log": ROOT_DIR / "documentation" / "content_audit_and_corrections.md",
        "Day 4 – Final Evaluation Report": ROOT_DIR / "FINAL_PROJECT_EVALUATION.md",
        "Day 5 – Cross-Industry Tests": ROOT_DIR / "documentation" / "functional_prompt_tests.md",
        "Day 5 – Submission & Showcase": ROOT_DIR / "documentation" / "SUBMISSION_READINESS_AND_SHOWCASE.md",
    }
    choice = st.selectbox("Select document to view", list(library_files.keys()))
    target_path = library_files[choice]
    if target_path.exists():
        content = target_path.read_text(encoding="utf-8")
        st.download_button(f"⬇️ Download {target_path.name}", content, target_path.name, "text/markdown")
        st.divider()
        st.markdown(content)
    else:
        st.warning(f"File not found: `{target_path}`")

# ---------------------------------------------------------------------------
# Tab 4: Inspect Raw Day 2 Prompt Modules
# ---------------------------------------------------------------------------
with tab_prompts:
    st.subheader("Reusable Day 2 Prompt Templates (`prompts/`)")
    prompt_files = sorted(PROMPTS_DIR.glob("*.md")) if PROMPTS_DIR.exists() else []
    if not prompt_files:
        st.warning("No prompt files found in `prompts/`.")
    else:
        sel = st.selectbox("Select prompt module", [p.name for p in prompt_files])
        p_path = PROMPTS_DIR / sel
        p_text = p_path.read_text(encoding="utf-8")
        st.download_button(f"⬇️ Download {sel}", p_text, sel, "text/markdown")
        st.code(p_text, language="markdown")
