"""
Sprezza Content Engine
======================
A Claude-powered creative partner for the Sprezza menswear media brand.

Usage:
    python engine.py substack    — Draft a Substack post
    python engine.py carousel    — Generate an IG carousel concept
    python engine.py partnership — Score a brand partnership fit
    python engine.py brainstorm  — Full strategic brainstorm session
"""

import anthropic
import sys
import json

# ---------------------------------------------------------------------------
# Brand context — injected into every prompt so Claude always operates
# from Sprezza's identity, not generic fashion knowledge.
# ---------------------------------------------------------------------------

SPREZZA_CONTEXT = """
You are the creative director and strategic partner for Sprezza, a modern
menswear media brand.

BRAND IDENTITY
- Sprezza helps men develop personal taste — not just buy more clothes
- Aesthetic references: Buck Mason (simplicity), Aimé Leon Dore (culture +
  storytelling), Highsnobiety (editorial + commerce)
- Core belief: better taste > more clothes
- Voice: confident, specific, culturally literate, never try-hard

PLATFORMS
- Substack: owned audience, editorial depth, monetization engine
- Instagram: growth flywheel via carousels and editorial visuals

BUSINESS GOALS
- Build a large, engaged audience from near-zero
- Generate brand partnership revenue
- Develop high-margin monetization (digital products, community, experiences)
- Become the category-defining platform for modern menswear culture

WHAT MAKES SPREZZA DIFFERENT
- We are NOT a generic fashion newsletter
- We connect taste, identity, and culture — not trend-chasing
- We write for the man who is developing his eye, not the hype collector
"""

REVENUE_LENS = """
When generating ideas, always consider:
1. Monetization path (affiliate, partnership, subscription, product)
2. Audience growth lever (shareability, search, community)
3. Execution simplicity (can one person do this week 1?)
4. Asymmetric upside (high reward relative to effort)
"""

# ---------------------------------------------------------------------------
# Core generator
# ---------------------------------------------------------------------------

client = anthropic.Anthropic()


def generate(system_extension: str, user_prompt: str, stream: bool = True) -> str:
    """Call Claude with Sprezza context + adaptive thinking, optionally streaming."""
    system = SPREZZA_CONTEXT + "\n\n" + REVENUE_LENS + "\n\n" + system_extension

    if stream:
        full_text = ""
        with client.messages.stream(
            model="claude-opus-4-6",
            max_tokens=4096,
            thinking={"type": "adaptive"},
            system=system,
            messages=[{"role": "user", "content": user_prompt}],
        ) as s:
            for event in s:
                if (
                    event.type == "content_block_delta"
                    and event.delta.type == "text_delta"
                ):
                    chunk = event.delta.text
                    print(chunk, end="", flush=True)
                    full_text += chunk
        print()  # newline after stream
        return full_text
    else:
        response = client.messages.create(
            model="claude-opus-4-6",
            max_tokens=4096,
            thinking={"type": "adaptive"},
            system=system,
            messages=[{"role": "user", "content": user_prompt}],
        )
        text = next((b.text for b in response.content if b.type == "text"), "")
        return text


# ---------------------------------------------------------------------------
# Modes
# ---------------------------------------------------------------------------

def draft_substack_post(topic: str | None = None) -> None:
    """Draft a Substack post in Sprezza's voice, designed to drive revenue."""
    if not topic:
        topic = input("What's the post topic or angle? → ").strip()

    system_ext = """
You are drafting a Substack post for Sprezza. The post must:
- Have a magnetic, specific headline (not clickbait — earned intrigue)
- Open with a scene or provocative observation, not a thesis statement
- Build toward a taste principle or cultural insight
- Include one natural, non-gross affiliate or product mention if relevant
- End with a call-to-action that drives subscriptions or replies
- Be 400–700 words. Punchy. No filler.

Format the output as:
HEADLINE: [headline]
PREVIEW TEXT: [1-sentence email preview]
---
[Full post body]
---
MONETIZATION NOTE: [how this post earns]
"""
    print("\n" + "─" * 60)
    print("SPREZZA SUBSTACK DRAFT")
    print("─" * 60 + "\n")
    generate(system_ext, f"Draft a Substack post about: {topic}")


def ideate_ig_carousel(angle: str | None = None) -> None:
    """Generate an Instagram carousel concept with slides and hooks."""
    if not angle:
        angle = input("What's the carousel angle or theme? → ").strip()

    system_ext = """
You are ideating an Instagram carousel for Sprezza. Each carousel must:
- Have a slide-1 hook that stops the scroll (specific, visual, opinionated)
- Tell a complete story across 5–8 slides
- Mix education and aspiration — never pure education
- End with a CTA slide that drives follows or link-in-bio clicks
- Be saveable (the ultimate IG metric — people save things they want to remember)

Format as:
CONCEPT TITLE: [internal title]
HOOK (Slide 1): [exact text for slide 1]
SLIDES:
  Slide 2: [content]
  Slide 3: [content]
  ...
CTA SLIDE: [text]
CAPTION HOOK: [first line of the caption — must stop the scroll in feed]
GROWTH NOTE: [why this carousel will perform]
"""
    print("\n" + "─" * 60)
    print("SPREZZA IG CAROUSEL CONCEPT")
    print("─" * 60 + "\n")
    generate(system_ext, f"Create an IG carousel concept about: {angle}")


def score_partnership(brand: str | None = None) -> None:
    """Score a brand partnership fit and draft a pitch concept."""
    if not brand:
        brand = input("Which brand do you want to evaluate? → ").strip()

    system_ext = """
You are evaluating a potential brand partnership for Sprezza. Assess:
1. CULTURAL FIT (0–10): Does this brand share Sprezza's values of taste over hype?
2. AUDIENCE ALIGNMENT (0–10): Does their customer = Sprezza reader?
3. REVENUE POTENTIAL: Estimated deal range (sponsored post / affiliate / collab)
4. PITCH ANGLE: What's the story we'd tell together?
5. RED FLAGS: Any reasons this would hurt Sprezza's credibility?

Then write a short pitch email Sprezza could send to the brand.

Be honest. Reject bad fits clearly.
"""
    print("\n" + "─" * 60)
    print(f"SPREZZA PARTNERSHIP ANALYSIS: {brand.upper()}")
    print("─" * 60 + "\n")
    generate(system_ext, f"Evaluate a partnership between Sprezza and {brand}.")


def full_brainstorm() -> None:
    """Run a full strategic brainstorm: ideas, unfair advantages, and a 90-day sprint."""
    system_ext = """
You are running a full strategic brainstorm for Sprezza. Think like a founder
building a $10M+ media brand. Be specific. No generic advice.

Structure your response as:

## 5 HIGH-LEVERAGE IDEAS
For each: Concept | Why it works | Monetization | Execution steps | Revenue potential

## 2 UNFAIR ADVANTAGE PLAYS
Ideas most brands wouldn't think of. Leverage Sprezza's taste positioning.

## 3 BRAND PARTNERSHIP CONCEPTS
Specific "Sprezza x [Brand]" pitches with revenue model.

## 90-DAY ALL-IN SPRINT
If we focused on ONE strategy for 90 days — what is it, and what does it look like
week by week?
"""
    print("\n" + "─" * 60)
    print("SPREZZA FULL STRATEGIC BRAINSTORM")
    print("─" * 60 + "\n")
    generate(system_ext, "Run a full Sprezza strategic brainstorm session.")


# ---------------------------------------------------------------------------
# CLI router
# ---------------------------------------------------------------------------

MODES = {
    "substack": draft_substack_post,
    "carousel": ideate_ig_carousel,
    "partnership": score_partnership,
    "brainstorm": full_brainstorm,
}

HELP = """
Sprezza Content Engine — powered by Claude Opus 4.6

Commands:
  python engine.py substack    [topic]    Draft a Substack post
  python engine.py carousel    [angle]    Generate an IG carousel concept
  python engine.py partnership [brand]    Score a brand partnership
  python engine.py brainstorm            Full strategic brainstorm

Examples:
  python engine.py substack "why men stopped dressing well after 30"
  python engine.py carousel "the 5 wardrobe pieces that never go out of style"
  python engine.py partnership "Loro Piana"
  python engine.py brainstorm
"""


def main() -> None:
    if len(sys.argv) < 2 or sys.argv[1] not in MODES:
        print(HELP)
        sys.exit(0)

    mode = sys.argv[1]
    arg = " ".join(sys.argv[2:]) if len(sys.argv) > 2 else None

    fn = MODES[mode]
    # brainstorm takes no arg
    if mode == "brainstorm":
        fn()
    else:
        fn(arg)


if __name__ == "__main__":
    main()
