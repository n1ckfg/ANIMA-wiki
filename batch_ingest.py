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
    ("0", "Doing Time", ["time"], "A brief opening question about doing [[Time]].", ["[[Time]] is an active process one must endure."], ["> .....DOING TIME?"], ["[[Time]]"]),
    ("00", "No Hurry", ["time", "space"], "An instruction to settle into [[Space]] and take [[Time]].", ["There is no need to rush."], ["> .....THERE IS NO HURRY .....SETTLE IN"], ["[[Time]]", "[[Space]]"]),
    ("000", "Find Some Space", ["space"], "Encourages finding [[Space]] anywhere to do more.", ["[[Space]] is a prerequisite for action."], ["> ......AND FIND SOME SPACE .....ANYWHERE IS FINE ....TO DO MORE....."], ["[[Space]]"]),
    ("0000", "Consumers Rule", ["consumption", "revolution"], "A sarcastic take on the workers paradise replaced by [[Consumption]].", ["The [[Revolution]] has been replaced by [[Consumption]].", "People wait for free things."], ["> ......THE REVOLUTION IS 'OVER' ......THE WORKER'S PARADISE 'REVISED'"], ["[[Consumption]]", "[[Revolution]]"]),
    ("00000", "Utopia Made For Us", ["utopia", "history"], "References historical figures who shaped the current [[Utopia]].", ["The modern world was shaped by industrialists like [[Henry Ford]], revolutionaries like [[Karl Marx]], and figures like [[Jesus Christ]] and [[Andre Breton]]."], ["> ...............MADE BY HENRY FORD ......BY KARL MARX ......BY JESUS CHRIST .......ANDRE BRETON"], ["[[Henry Ford]]", "[[Karl Marx]]", "[[Jesus Christ]]", "[[Andre Breton]]", "[[Utopia]]"]),
    ("000000", "Generation X", ["generation-x", "logic"], "A rejection of past rules in favor of logic and [[Generation X]].", ["Past rules and television narratives should be forgotten."], ["> .........FORGET THE RULES ........THIS GENERATION, 'X'!"], ["[[Generation X]]"]),
    ("0000000", "Image is Nothing", ["image", "hollywood"], "A critique of [[Image]], referencing [[Sunset Boulevard]].", ["[[Image]] might not be as important as claimed, or it's an inescapable ride."], ["> **'IMAGE IS NOTHING!'**"], ["[[Image]]", "[[Sunset Boulevard]]"]),
    ("00000000", "Opiate of the Consumer", ["consumption", "marxism"], "A play on Marx's opiate quote, applied to modern [[Consumption]].", ["[[Consumption]] is the new opiate of the masses."], ["> 'AN OPIATE OF THE FUCKING CONSUMER!'"], ["[[Karl Marx]]", "[[Consumption]]"]),
    ("00000000x", "Opiate of the Consumer (Alt)", ["consumption"], "Alternative format emphasizing [[Consumption]].", ["[[Consumption]] provides a rush, but nothing more."], ["> SEE? You feel the rush. \n> Nothing more..."], ["[[Consumption]]"]),
    ("0000000x", "Image is Nothing (Alt)", ["image"], "Alternative format focusing on [[Image]].", ["The ride of life is directed down [[Sunset Boulevard]]."], ["> TO WORK! DOWN SUNSET BOULEVARD....THE RIDE OF LIFE!"], ["[[Image]]", "[[Sunset Boulevard]]"]),
    ("001", "Don't Like Words", ["text", "revolution"], "A defense of text over virtualized [[Revolution]].", ["Some ideas and [[Revolution]]s cannot be 're-virtualized'."], ["> .......SOME REVOLUTIONS CAN'T BE 'DEPICTED'"], ["[[Revolution]]"]),
    ("0010-end", "Talk to the Editors", ["web", "editors"], "A meta-commentary on the digital [[Web]] space as a transit stop.", ["The browser space is a homeless transit stop, not a warm box."], ["> .......THE BROWSER SEEKS ......NEW PIXELS GLOW ........VOICES ARE HEARD .......IT'S 'HOMELESS' HERE"], ["[[Web]]"]),
    ("001a", "No Fun Buttons", ["web-design", "utopia"], "A rejection of flashy [[Web Design]] and shockwave animations.", ["Generic stylesheets and raw text are preferred to anaesthetizing graphics."], ["> .......NO TEXT-LESS 'COOL' GRAPHICS HERE .....TO AESTHETICIZE THE TASK"], ["[[Web Design]]", "[[Utopia]]"]),
    ("001aa", "Web-Masters Studying You", ["surveillance", "web"], "A warning about [[Surveillance]] by webmasters while rushing through the [[Web]].", ["Academics and webmasters observe users who are in a hurry.", "Browsers betray user identity."], ["> ....BECAUSE YOU WERE IN A HURRY ......YOU DIDN'T NOTICE ......THAT THEY .....WEB-MASTERS ALL  ....WERE STUDYING YOU!"], ["[[Surveillance]]", "[[Web]]"]),
    ("001b", "No Time to Do Time", ["time", "speed"], "A critique of internet cruising and upgrading to kill [[Time]].", ["The speed of light and constant upgrades are attempts to kill [[Time]]."], ["> ......TO KILL ALL TIME ....THE SPEED OF LIGHT? ....AND THEN WHAT?"], ["[[Time]]", "[[Speed]]"]),
    ("001bb", "Lifeware and After-life", ["software", "consumerism"], "A reflection on free [[Software]] and the distraction of plugins.", ["Plugins and freeware exist to fill a need or distract user [[Attention]]."], ["> .....AND WITH A ZILLION PLUG-INS, TO FILL THE NEED ...DISTRACT? ........SHAREWARE .....FREEWARE ......LIFEWARE"], ["[[Software]]", "[[Attention]]"]),
    ("002", "Old Man Groans", ["revolution", "choice"], "A prompt forcing the user to scroll to understand [[Revolution]].", ["Understanding change requires the effort of scrolling and taking [[Time]]."], ["> ....TO KNOW REVOLUTION, TO KNOW CHANGE, YOU HAVE TO SCROLL .....SOME 'TIME'"], ["[[Revolution]]", "[[Time]]"]),
    ("002b", "Who Needs Humans", ["browsers", "labor"], "A technological divide based on browser choice between [[Macworld]] and others.", ["Certain browsers make [[Consumption]] easy while others require manual [[Labor]]."], ["> .....BECAUSE YOU'VE GOT A MACWORLD BROWSER .....YOU HAVE TO WORK, YOU DIDN'T BUILD"], ["[[Labor]]", "[[Macworld]]", "[[Consumption]]"]),
    ("003", "Time Going Soft", ["time", "space"], "A metaphysical statement about [[Time]] beyond physical [[Space]].", ["Beyond physical walls, there is only [[Time]], which is 'going soft'."], ["> ....BECAUSE, BEYOND SPACE (MEANING, WALLS) THERE IS ONLY TIME ......THAT'S GOING 'SOFT'"], ["[[Time]]", "[[Space]]"]),
    ("004", "Coded by Hand", ["coding", "labor"], "An acknowledgment of the invisible manual [[Labor]] behind [[Coding]] digital spaces.", ["The digital space is coded tag by tag by invisible workers."], ["> .....IS CODED, TAG BY TAG, WITH HAND, THIS 'THAT'"], ["[[Labor]]", "[[Coding]]"]),
    ("005", "Ghosts of Revolutions", ["revolution"], "A reflection on expired definitions of [[Revolution]].", ["All definitions of [[Revolution]] have expired, leaving only fame and blame."], ["> .......BECAUSE ALL DEFINITIONS OF REVOLUTION HAVE EXPIRED!"], ["[[Revolution]]"]),
    ("006", "Power Brokers", ["power", "academia"], "A critique of entrenched [[Power]] brokers in corporations and [[Academia]].", ["[[Power]] brokers condemn the public to 'do more time' for profit."], ["> ....AND ALL YOUR UNIVERSITIES, ENTRENCHED .....CONDEMNING  US TO DO 'MORE TIME!'"], ["[[Academia]]", "[[Power]]"]),
    ("007", "Academics Making Money", ["academia", "time"], "A critique of [[Academia]] monetizing the [[Time]] of others.", ["[[Academia]] profits by analyzing the public's consumption of [[Time]]."], ["> .......THE ACADEMICS WERE MAKING .....TIME .....IS MONEY .....MAKING MORE!"], ["[[Academia]]", "[[Time]]"]),
    ("008", "A Graphics Fix", ["art", "distraction"], "A cynical view of [[Art]] as a mere 'graphics fix' to kill [[Time]].", ["[[Art]] is used superficially to distract and kill [[Time]]."], ["> ......\"WE NEED SOME ART, TO KILL SOME TIME!\", SOME DATA BOYS WILL SAY"], ["[[Art]]", "[[Time]]"]),
    ("009", "Hollywood of Middle Ages", ["hollywood", "fear"], "A dystopian view of the approaching year 2000, driven by [[Fear]] and [[Hollywood]].", ["Society is retreating to a new 'Middle Ages' driven by [[Fear]] and profit."], ["> ...........BACK TO THE HOLLYWOOD OF 'MIDDLE AGES' NOW! .....WHERE PROFITS SOAR LIKE FEAR DESCENDS"], ["[[Hollywood]]", "[[Fear]]"]),
    ("009b", "When Things Collapse", ["collapse", "technology"], "A speculative question about what happens during a technological [[Collapse]].", ["When technology undergoes a [[Collapse]], only [[Time]] and text will remain."], ["> .....AND THE WHOLE DAMNED THING STOPS WORKING, SO? ....\"WHO'S GOING TO MAKE OUR SOFTWARE THEN?\""], ["[[Collapse]]", "[[Time]]"]),
    ("01Nov92", "Expansion of Now", ["time"], "A philosophical definition of [[Time]] and the [[Now]].", ["[[Time]] is an expansion of the present [[Now]]."], ["> Time is an\n> \n> Expansion of\n> \n> Now."], ["[[Time]]", "[[Now]]"]),
    ("02816", "Empty 02816", ["empty"], "An empty file.", ["This file contains no text."], [""], []),
    ("02Apr90", "Metaphor of Spiritual Reality", ["life", "spirituality"], "A reflection on [[Life]] and [[Spirituality]].", ["[[Life]] is a metaphor expressing a spiritual reality."], ["> Life is but a\n> \n> Metaphor of a\n> \n> Spiritual Reality"], ["[[Life]]", "[[Spirituality]]"]),
    ("02May90", "Non-Model Communication", ["communication", "art"], "A theoretical text about non-model [[Communication]] and [[Emotion]].", ["Non-model [[Communication]] is free of structural models and based on [[Emotion]].", "[[Art]] is often segregated non-model communication."], ["> Non-model communication is model-free communication and needs no models to convey its message."], ["[[Communication]]", "[[Art]]", "[[Emotion]]"])
]

entities = ["Henry Ford", "Karl Marx", "Jesus Christ", "Andre Breton", "Sunset Boulevard", "Macworld"]
concepts = ["Time", "Space", "Consumption", "Revolution", "Utopia", "Generation X", "Image", "Web", "Web Design", "Surveillance", "Speed", "Software", "Attention", "Labor", "Coding", "Academia", "Power", "Art", "Hollywood", "Fear", "Collapse", "Now", "Life", "Spirituality", "Communication", "Emotion"]

# Write Entities
for ent in entities:
    path = ENTITIES_DIR / f"{ent.replace(' ', '')}.md"
    if not path.exists():
        path.write_text(f"---\ntitle: \"{ent}\"\ntype: entity\ntags: []\nlast_updated: {today}\n---\n\n## Overview\n[[{ent}]] is an entity referenced in the Digearth texts.\n", encoding="utf-8")

# Write Concepts
for con in concepts:
    path = CONCEPTS_DIR / f"{con.replace(' ', '')}.md"
    if not path.exists():
        path.write_text(f"---\ntitle: \"{con}\"\ntype: concept\ntags: []\nlast_updated: {today}\n---\n\n## Overview\n[[{con}]] is a conceptual theme in the Digearth texts.\n", encoding="utf-8")

index_entries = []
log_entries = []

# Write Sources
for slug, title, tags, summary, claims, quotes, connections in pages:
    tags_str = ", ".join(f'"{t}"' for t in tags)
    claims_str = "\n".join(f"- {c}" for c in claims) if claims else ""
    quotes_str = "\n".join(quotes) if quotes else ""
    conn_str = "\n".join(f"- {c}" for c in connections) if connections else ""
    
    content = f"""---
title: "{title}"
type: source
tags: [{tags_str}]
date: {today}
source_file: raw/Digearth_md/{slug}.md
last_updated: {today}
---

## Summary
{summary}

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
    index_entries.append(f"- [{title}](sources/{slug}.md) — {summary}")
    log_entries.append(f"## [{today}] ingest | {title}\n\nAdded source.")

# Read and Update Index File
if not INDEX_FILE.exists():
    INDEX_FILE.write_text("# Wiki Index\n\n## Overview\n- [Overview](overview.md) — living synthesis\n\n## Sources\n\n## Entities\n\n## Concepts\n\n## Syntheses\n", encoding="utf-8")

idx_content = INDEX_FILE.read_text(encoding="utf-8")
new_index_str = "\n".join(index_entries)

if "## Sources" in idx_content:
    idx_content = idx_content.replace("## Sources", "## Sources\n" + new_index_str)
else:
    idx_content += "\n## Sources\n" + new_index_str + "\n"
INDEX_FILE.write_text(idx_content, encoding="utf-8")

# Read and Update Log File
if not LOG_FILE.exists():
    LOG_FILE.write_text("", encoding="utf-8")

log_content = LOG_FILE.read_text(encoding="utf-8")
new_log_str = "\n\n".join(log_entries)
LOG_FILE.write_text(new_log_str + "\n\n" + log_content, encoding="utf-8")

# Read and Update Overview File
overview_update = f"The wiki contains a series of poetic and structural texts from the 'Digearth' collection, extensively exploring themes of [[Time]], [[Space]], [[Consumption]], and the nature of the [[Web]] and [[Communication]]."

if not OVERVIEW_FILE.exists():
    OVERVIEW_FILE.write_text("# Overview\n\n", encoding="utf-8")

ov_content = OVERVIEW_FILE.read_text(encoding="utf-8")
OVERVIEW_FILE.write_text(ov_content + "\n\n" + overview_update, encoding="utf-8")

print("Batch ingest completed successfully.")
