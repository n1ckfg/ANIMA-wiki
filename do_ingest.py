import os
import re
from pathlib import Path
from datetime import date

WIKI_DIR = Path("wiki")
SOURCES_DIR = WIKI_DIR / "sources"
CONCEPTS_DIR = WIKI_DIR / "concepts"
ENTITIES_DIR = WIKI_DIR / "entities"
INDEX_FILE = WIKI_DIR / "index.md"
LOG_FILE = WIKI_DIR / "log.md"
OVERVIEW_FILE = WIKI_DIR / "overview.md"

SOURCES_DIR.mkdir(parents=True, exist_ok=True)
CONCEPTS_DIR.mkdir(parents=True, exist_ok=True)
ENTITIES_DIR.mkdir(parents=True, exist_ok=True)

today = date.today().isoformat()

pages = [
    {
        "slug": "03dec91",
        "title": "Yin - Yang",
        "tags": ["philosophy", "spirit", "body"],
        "summary": "A short poem reflecting on the relationship between body, mind, and spirit.",
        "claims": ["The spirit can take the body for a walk, and vice versa."],
        "quotes": ["> Your body-mind"],
        "connections": ["[[Spirit]]", "[[Body]]", "[[Yin]]", "[[Yang]]"],
        "source_file": "raw/Digearth_md/03Dec91.md"
    },
    {
        "slug": "04aug91",
        "title": "The Real Image",
        "tags": ["reality", "imaginary", "truth"],
        "summary": "A brief statement on how Truth links the Imaginary and Reality.",
        "claims": ["Truth is the link between the Imaginary and Reality."],
        "quotes": ["> The link Between the Imaginary and Reality is Truth."],
        "connections": ["[[Truth]]", "[[Reality]]", "[[Imaginary]]"],
        "source_file": "raw/Digearth_md/04Aug91.md"
    },
    {
        "slug": "04jul92",
        "title": "E=mc2",
        "tags": ["physics", "energy", "mass"],
        "summary": "Reflections on Einstein's equation, suggesting the speed of light is a ratio between energy and mass.",
        "claims": ["The speed of light is constant because it expresses the ratio between Energy and Mass.", "Only that which has mass must obey the speed of light."],
        "quotes": ["> Since mass is coalesced energy, or energy slowed down to it's 'solid' form"],
        "connections": ["[[Albert Einstein]]", "[[Energy]]", "[[Mass]]", "[[Speed of Light]]", "[[Relativity]]"],
        "source_file": "raw/Digearth_md/04Jul92.md"
    },
    {
        "slug": "05nov87",
        "title": "Now Please",
        "tags": ["time", "pleasure"],
        "summary": "A poem defining pleasure as a transporter to 'Nowness'.",
        "claims": ["Pleasure transports one to Nowness.", "Nowness is a benefit of achieving pleasure."],
        "quotes": ["> Pleasure is a Transporter to Nowness."],
        "connections": ["[[Pleasure]]", "[[Nowness]]"],
        "source_file": "raw/Digearth_md/05Nov87.md"
    },
    {
        "slug": "06mar87",
        "title": "Shadows of Dimension",
        "tags": ["dimensions", "reality"],
        "summary": "Speculation on higher and lower dimensions, comparing them to shadows.",
        "claims": ["Shadows of the fourth dimension can be represented as a three-dimensional object."],
        "quotes": ["> Perhaps there is a one dimensional 'Shadow' from a two dimensional World."],
        "connections": ["[[Dimensions]]", "[[Reality]]", "[[Shadows]]"],
        "source_file": "raw/Digearth_md/06Mar87.md"
    },
    {
        "slug": "07apr90",
        "title": "Actual Reality and Models",
        "tags": ["reality", "models"],
        "summary": "A definition of actual reality through the lens of models and perceptions.",
        "claims": ["A model works if filtered perceptions of Actual Reality agree with it."],
        "quotes": ["> If a model is working, it can become Actual Reality?"],
        "connections": ["[[Actual Reality]]", "[[Models]]", "[[Perception]]"],
        "source_file": "raw/Digearth_md/07Apr90.md"
    },
    {
        "slug": "08jun91",
        "title": "Time Cometh",
        "tags": ["time", "humor"],
        "summary": "A poetic reflection on humor as an axis shifting from timelessness to time.",
        "claims": ["Humor shifts existence from timelessness to time here."],
        "quotes": ["> Humor is an Axis of shift From timelessness To time here."],
        "connections": ["[[Time]]", "[[Timelessness]]", "[[Humor]]"],
        "source_file": "raw/Digearth_md/08Jun91.md"
    },
    {
        "slug": "08nov91",
        "title": "The End of 'End'",
        "tags": ["time", "thought", "growth"],
        "summary": "A long poem exploring the concepts of 'End', 'Thought', and 'Time'.",
        "claims": ["Leaving the concept of 'End' behind allows 'Thought' to project through 'Now'."],
        "quotes": ["> Only 'Thought' can Tear us from here, Where we would Die to live."],
        "connections": ["[[Thought]]", "[[Growth]]", "[[Time]]", "[[End]]"],
        "source_file": "raw/Digearth_md/08Nov91.md"
    },
    {
        "slug": "08sep88",
        "title": "Metaphors",
        "tags": ["art", "metaphor"],
        "summary": "A quote from Sting emphasizing the necessity of metaphors for art.",
        "claims": ["There is no art without metaphors."],
        "quotes": ["> Metaphors -- Without them there is no art."],
        "connections": ["[[Metaphor]]", "[[Art]]", "[[Sting]]"],
        "source_file": "raw/Digearth_md/08Sep88.md"
    },
    {
        "slug": "1-286",
        "title": "The Common Star of Unknowing",
        "tags": ["poetry", "fragment"],
        "summary": "A single line fragment referring to 'The Common Star of Unknowing'.",
        "claims": [],
        "quotes": ["> The Common Star of Unknowing"],
        "connections": ["[[Unknowing]]"],
        "source_file": "raw/Digearth_md/1_286.md"
    },
    {
        "slug": "1-813",
        "title": "Digital Earth",
        "tags": ["technology", "community", "digital-earth"],
        "summary": "A statement on Digital Earth's goal to unite diverse communities through technology.",
        "claims": ["Digital Earth aims to make cultural promises of technology real by making the uniting web visible."],
        "quotes": ["> Digital Earth wants to make the widening cultural promises of technology real"],
        "connections": ["[[Digital Earth]]", "[[Technology]]", "[[Community]]", "[[Web]]"],
        "source_file": "raw/Digearth_md/1_813.md"
    },
    {
        "slug": "1",
        "title": "Nomadic Architecture",
        "tags": ["architecture", "culture", "nomadic"],
        "summary": "Notes defining Nomadic Architecture as the total way a culture uses time and space.",
        "claims": ["Architecture includes how a culture conceptualizes its social existence in time and space.", "The chronotope of a culture addresses how it communicates with itself and the world."],
        "quotes": ["> I define architecture in the broadest terms to include not only built structures but also the total way in which a culture uses time and space"],
        "connections": ["[[Nomadic Architecture]]", "[[Ismaili]]", "[[Gujerati]]", "[[Chronotope]]", "[[Space]]", "[[Time]]"],
        "source_file": "raw/Digearth_md/1.md"
    },
    {
        "slug": "10-277",
        "title": "Cupped in the hands",
        "tags": ["poetry", "fragment"],
        "summary": "A single line fragment: 'Cupped in the hands'.",
        "claims": [],
        "quotes": ["> Cupped in the hands"],
        "connections": ["[[Hands]]"],
        "source_file": "raw/Digearth_md/10_277.md"
    },
    {
        "slug": "10mar90",
        "title": "Not Really Now",
        "tags": ["time", "reality", "now"],
        "summary": "A short reflection on the coexistence of all realities when the question of 'now' is omitted.",
        "claims": ["If you don't ask 'Which one is now', all realities exist."],
        "quotes": ["> If you omit asking the question, \"Which one is now ,\" All realities exist."],
        "connections": ["[[Now]]", "[[Reality]]"],
        "source_file": "raw/Digearth_md/10Mar90.md"
    },
    {
        "slug": "10oct91",
        "title": "I Love Us",
        "tags": ["love", "transcendence", "time"],
        "summary": "A poem about transcending time through love and returning to the body.",
        "claims": ["We transcend time only as we intertwine our routes of return to our bodies."],
        "quotes": ["> Realizing we Have transcended Time"],
        "connections": ["[[Love]]", "[[Time]]", "[[Transcendence]]"],
        "source_file": "raw/Digearth_md/10Oct91.md"
    },
    {
        "slug": "11-276",
        "title": "The mirror of the future",
        "tags": ["poetry", "fragment", "future"],
        "summary": "A single line fragment: 'the mirror of the future'.",
        "claims": [],
        "quotes": ["> the mirror of the future"],
        "connections": ["[[Future]]", "[[Mirror]]"],
        "source_file": "raw/Digearth_md/11_276.md"
    },
    {
        "slug": "11aoct91",
        "title": "Detecting our Spirit",
        "tags": ["spirit", "psychology", "id"],
        "summary": "Notes on detecting the spirit and distinguishing it from the Id.",
        "claims": ["We detect our spirit by believing in it.", "The Id makes irrational value judgments stored in the rational mind."],
        "quotes": ["> We detect our spirit by believing in it. Like superheterodyning."],
        "connections": ["[[Spirit]]", "[[Id]]", "[[Rational Mind]]"],
        "source_file": "raw/Digearth_md/11aOct91.md"
    },
    {
        "slug": "11oct91",
        "title": "Mind and Metaphor",
        "tags": ["mind", "metaphor", "dreams"],
        "summary": "Thoughts on metaphor as interpolation and its role in dreams.",
        "claims": ["Metaphor is a form of interpolation.", "In dreams, the spirit communicates to the cognitive mind through metaphor."],
        "quotes": ["> In dreams the spirit can communicate to the cognitive mind intuitively through metaphor."],
        "connections": ["[[Mind]]", "[[Metaphor]]", "[[Dreams]]", "[[Spirit]]"],
        "source_file": "raw/Digearth_md/11Oct91.md"
    },
    {
        "slug": "12-275",
        "title": "Magnifies",
        "tags": ["poetry", "fragment"],
        "summary": "A single word fragment: 'magnifies'.",
        "claims": [],
        "quotes": ["> magnifies"],
        "connections": ["[[Magnification]]"],
        "source_file": "raw/Digearth_md/12_275.md"
    },
    {
        "slug": "12oct89",
        "title": "Shared Reality",
        "tags": ["reality", "experience"],
        "summary": "A poem defining reality as a shared experience of being together.",
        "claims": ["Reality is the shared experience of being there, together."],
        "quotes": ["> That is reality: The experience Of being."],
        "connections": ["[[Reality]]", "[[Experience]]"],
        "source_file": "raw/Digearth_md/12Oct89.md"
    },
    {
        "slug": "12sep92",
        "title": "Leaving Mass",
        "tags": ["physics", "mass", "acceleration", "spirituality"],
        "summary": "A lengthy speculation combining physics (E=mc2) and spirituality, suggesting the spiritual dimension involves acceleration away from mass.",
        "claims": ["The third dimension (space) may be created by the fourth (time).", "Our spirits might be a constant acceleration away from us (c2)."],
        "quotes": ["> Accelerate to the speed of soul."],
        "connections": ["[[Albert Einstein]]", "[[Mass]]", "[[Acceleration]]", "[[Soul]]", "[[Space]]", "[[Time]]"],
        "source_file": "raw/Digearth_md/12Sep92.md"
    },
    {
        "slug": "13-274",
        "title": "The design",
        "tags": ["poetry", "fragment"],
        "summary": "A short fragment: 'the design'.",
        "claims": [],
        "quotes": ["> the design"],
        "connections": ["[[Design]]"],
        "source_file": "raw/Digearth_md/13_274.md"
    },
    {
        "slug": "13aug86",
        "title": "Reality is...",
        "tags": ["reality", "human-nature", "models"],
        "summary": "Definitions of reality and human nature involving perception and modeling.",
        "claims": ["Reality is what we perceive and attempt to model.", "Human nature involves building models, questioning them, and passing judgment."],
        "quotes": ["> Reality is that which we perceive and attempt to model."],
        "connections": ["[[Reality]]", "[[Human Nature]]", "[[Models]]"],
        "source_file": "raw/Digearth_md/13Aug86.md"
    },
    {
        "slug": "13dec91",
        "title": "The Concept of Pre-Thoughts",
        "tags": ["psychology", "thought", "pre-thought"],
        "summary": "An exploration of the idea that thoughts are fully formed prior to their conscious recognition.",
        "claims": ["Thoughts may be fully formed prior to recognition.", "Thinking is partly revealing already established features of a thought."],
        "quotes": ["> What is the nature of Pre-Thought ?"],
        "connections": ["[[Pre-Thought]]", "[[Thought]]", "[[Consciousness]]"],
        "source_file": "raw/Digearth_md/13Dec91.md"
    },
    {
        "slug": "14-273",
        "title": "Of our palms",
        "tags": ["poetry", "fragment"],
        "summary": "A short fragment: 'of our palms'.",
        "claims": [],
        "quotes": ["> of our palms"],
        "connections": ["[[Palms]]"],
        "source_file": "raw/Digearth_md/14_273.md"
    },
    {
        "slug": "14apr97",
        "title": "Time and Black Holes",
        "tags": ["physics", "time", "black-holes"],
        "summary": "Reflections on Stephen Hawking's concepts of black holes and the passage of time.",
        "claims": ["Life speeding up might be a pre-cognition of crossing our own event horizon."],
        "quotes": ["> Perhaps our experience of life sped up is a pre-cognition of our destiny: to cross our own event horizon."],
        "connections": ["[[Stephen Hawking]]", "[[Black Holes]]", "[[Time]]", "[[Event Horizon]]"],
        "source_file": "raw/Digearth_md/14Apr97.md"
    },
    {
        "slug": "15-272",
        "title": "Dripping out of our control",
        "tags": ["poetry", "fragment"],
        "summary": "A short fragment about loss of control.",
        "claims": [],
        "quotes": ["> dripping out of and dripping out of our control"],
        "connections": ["[[Control]]"],
        "source_file": "raw/Digearth_md/15_272.md"
    },
    {
        "slug": "16-271",
        "title": "Between our fingers",
        "tags": ["poetry", "fragment"],
        "summary": "A short fragment: 'between our fingers'.",
        "claims": [],
        "quotes": ["> between our fingers"],
        "connections": ["[[Fingers]]"],
        "source_file": "raw/Digearth_md/16_271.md"
    },
    {
        "slug": "16aug86",
        "title": "Understanding",
        "tags": ["philosophy", "understanding", "models"],
        "summary": "A definition of understanding in relation to models of reality.",
        "claims": ["Understanding occurs when your model of reality is in sync with actual reality, and discrepancies are minimal and identifiable."],
        "quotes": ["> Understanding is when your model of reality is in sync with actual reality"],
        "connections": ["[[Understanding]]", "[[Models]]", "[[Actual Reality]]"],
        "source_file": "raw/Digearth_md/16Aug86.md"
    },
    {
        "slug": "17-270",
        "title": "Disappears",
        "tags": ["poetry", "fragment"],
        "summary": "A short fragment: 'disappears'.",
        "claims": [],
        "quotes": ["> disappears / disappears"],
        "connections": ["[[Disappearance]]"],
        "source_file": "raw/Digearth_md/17_270.md"
    }
]

for page in pages:
    slug = page["slug"]
    title = page["title"]
    tags_str = ", ".join(f'"{t}"' for t in page["tags"])
    claims_str = "\n".join(f"- {c}" for c in page["claims"]) if page["claims"] else "- None."
    quotes_str = "\n".join(page["quotes"]) if page["quotes"] else "- None."
    conn_str = "\n".join(f"- {c}" for c in page["connections"]) if page["connections"] else "- None."
    
    content = f"""---
title: "{title}"
type: source
tags: [{tags_str}]
date: {today}
source_file: {page["source_file"]}
last_updated: {today}
---

## Summary
{page["summary"]}

## Key Claims
{claims_str}

## Key Quotes
{quotes_str}

## Connections
{conn_str}

## Contradictions
- None noted.
"""
    (SOURCES_DIR / f"{slug}.md").write_text(content, encoding="utf-8")

    # Create Concepts
    for concept in page["connections"]:
        if concept.startswith("[[") and concept.endswith("]]"):
            concept_name = concept[2:-2]
            is_entity = concept_name in ["Stephen Hawking", "Sting", "Albert Einstein", "Ismaili", "Gujerati"]
            folder = ENTITIES_DIR if is_entity else CONCEPTS_DIR
            c_slug = concept_name.replace(" ", "")
            c_path = folder / f"{c_slug}.md"
            if not c_path.exists():
                c_type = "entity" if is_entity else "concept"
                c_content = f"""---
title: "{concept_name}"
type: {c_type}
tags: []
last_updated: {today}
---

## Overview
[[{concept_name}]] is referenced in the Digearth texts.
"""
                c_path.write_text(c_content, encoding="utf-8")

index_entries = [f"- [{p['title']}](sources/{p['slug']}.md) — {p['summary']}" for p in pages]
if not INDEX_FILE.exists():
    INDEX_FILE.write_text("# Wiki Index\n\n## Overview\n- [Overview](overview.md) — living synthesis\n\n## Sources\n\n## Entities\n\n## Concepts\n\n## Syntheses\n", encoding="utf-8")

idx_content = INDEX_FILE.read_text(encoding="utf-8")
new_index_str = "\n".join(index_entries)

if "## Sources" in idx_content:
    idx_content = idx_content.replace("## Sources", "## Sources\n" + new_index_str)
else:
    idx_content += "\n## Sources\n" + new_index_str + "\n"
INDEX_FILE.write_text(idx_content, encoding="utf-8")

log_entries = [f"## [{today}] ingest | {p['title']}\n\nAdded source: {p['title']}" for p in pages]
if not LOG_FILE.exists():
    LOG_FILE.write_text("", encoding="utf-8")
log_content = LOG_FILE.read_text(encoding="utf-8")
new_log_str = "\n\n".join(log_entries)
LOG_FILE.write_text(new_log_str + "\n\n" + log_content, encoding="utf-8")

overview_update = f"The wiki contains additional poetic and structural texts from the 'Digearth' collection, exploring metaphysical concepts such as [[Time]], [[Space]], [[Reality]], and the relationship between [[Mass]] and [[Energy]]."
if not OVERVIEW_FILE.exists():
    OVERVIEW_FILE.write_text("# Overview\n\n", encoding="utf-8")
ov_content = OVERVIEW_FILE.read_text(encoding="utf-8")
if overview_update not in ov_content:
    OVERVIEW_FILE.write_text(ov_content + "\n\n" + overview_update, encoding="utf-8")

print("Batch ingest completed successfully.")
