import os
import json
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

with open("files_content.json", "r") as f:
    data = json.load(f)

# Global trackers
all_entities = set()
all_concepts = set()
index_entries = []
log_entries = []

# Keywords to match concepts
concept_keywords = {
    "Time": ["Time", "time"],
    "Space": ["Space", "space"],
    "Energy": ["Energy", "energy"],
    "Life": ["Life", "life"],
    "Memory": ["Memory", "memory", "remember"],
    "Revolution": ["Revolution", "revolution", "revolt"],
    "Identity": ["Identity", "identity", "Canadian"],
    "Digital Earth": ["Digital Earth", "digital earth"],
    "Feeling": ["feeling", "Feelings", "Emotion"]
}

# Keywords to match entities
entity_keywords = {
    "Oliver Hockenhull": ["Oliver Hockenhull", "Hockenhull"],
    "Madeline L'Engle": ["Madeline L'Engle"],
    "Vancouver Sun": ["Vancouver Sun"]
}

for filename, content in data.items():
    slug = filename.replace(".md", "")
    
    # Extract Title
    title = slug
    lines = [line.strip() for line in content.split("\n") if line.strip()]
    if lines:
        first_line = lines[0]
        if first_line.startswith("#"):
            title = first_line.lstrip("#* ").strip()
        elif first_line.startswith("**"):
            title = first_line.replace("**", "").strip()
        else:
            title = slug
    
    if not title:
        title = slug

    # Extract Summary
    summary = ""
    text_lines = [l for l in lines if not l.startswith("#") and not l.startswith("[") and l]
    if text_lines:
        summary = " ".join(text_lines[:2])
    if not summary:
        summary = "A fragment from the Digearth collection."
        
    if len(summary) > 200:
        summary = summary[:197] + "..."

    # Claims
    claims = []
    for l in text_lines:
        if "." in l:
            sentences = l.split(". ")
            for s in sentences:
                if len(s) > 20 and len(s) < 150:
                    claims.append(s.strip().replace("**", ""))
                    if len(claims) >= 3:
                        break
        if len(claims) >= 3:
            break
            
    if not claims:
        claims = ["The text presents a poetic or philosophical fragment."]

    # Quotes
    quotes = []
    for l in lines:
        if l.startswith(">") or l.startswith("\"") or l.startswith("**\""):
            quotes.append(l)
    if not quotes and text_lines:
        quotes.append(f"> {text_lines[0]}")

    # Entities and Concepts
    found_entities = set()
    found_concepts = set()
    
    for concept, kws in concept_keywords.items():
        for kw in kws:
            if kw in content:
                found_concepts.add(concept)
                all_concepts.add(concept)
                break
                
    for entity, kws in entity_keywords.items():
        for kw in kws:
            if kw in content:
                found_entities.add(entity)
                all_entities.add(entity)
                break

    tags = [c.lower().replace(" ", "-") for c in found_concepts]
    if not tags:
        tags = ["fragment"]

    # Connections
    connections = []
    for e in found_entities:
        connections.append(f"- Relates to [[{e}]]")
    for c in found_concepts:
        connections.append(f"- Explores the concept of [[{c}]]")
        
    tags_str = ", ".join(f'"{t}"' for t in tags)
    claims_str = "\n".join(f"- {c}" for c in claims)
    quotes_str = "\n".join(quotes[:3])
    conn_str = "\n".join(connections) if connections else "- None"
    
    # Write source page
    source_md = f"""---
title: "{title}"
type: source
tags: [{tags_str}]
date: {today}
source_file: raw/Digearth_md/{filename}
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
    (SOURCES_DIR / f"{slug}.md").write_text(source_md, encoding="utf-8")
    index_entries.append(f"- [{title}](sources/{slug}.md) — {summary[:100]}...")
    log_entries.append(f"## [{today}] ingest | {title}\n\nAdded source.")

# Write Entities
for ent in all_entities:
    path = ENTITIES_DIR / f"{ent.replace(' ', '')}.md"
    if not path.exists():
        path.write_text(f"---\ntitle: \"{ent}\"\ntype: entity\ntags: []\nlast_updated: {today}\n---\n\n## Overview\n[[{ent}]] is an entity referenced in the Digearth texts.\n", encoding="utf-8")

# Write Concepts
for con in all_concepts:
    path = CONCEPTS_DIR / f"{con.replace(' ', '')}.md"
    if not path.exists():
        path.write_text(f"---\ntitle: \"{con}\"\ntype: concept\ntags: []\nlast_updated: {today}\n---\n\n## Overview\n[[{con}]] is a conceptual theme in the Digearth texts.\n", encoding="utf-8")

# Update Index
if not INDEX_FILE.exists():
    INDEX_FILE.write_text("# Wiki Index\n\n## Overview\n- [Overview](overview.md) — living synthesis\n\n## Sources\n\n## Entities\n\n## Concepts\n\n## Syntheses\n", encoding="utf-8")

idx_content = INDEX_FILE.read_text(encoding="utf-8")
new_index_str = "\n".join(index_entries)

if "## Sources" in idx_content:
    idx_content = idx_content.replace("## Sources", "## Sources\n" + new_index_str)
else:
    idx_content += "\n## Sources\n" + new_index_str + "\n"
INDEX_FILE.write_text(idx_content, encoding="utf-8")

# Update Log
if not LOG_FILE.exists():
    LOG_FILE.write_text("", encoding="utf-8")

log_content = LOG_FILE.read_text(encoding="utf-8")
new_log_str = "\n\n".join(log_entries)
LOG_FILE.write_text(new_log_str + "\n\n" + log_content, encoding="utf-8")

# Update Overview
overview_update = f"The wiki contains additional philosophical, poetic, and media-theory fragments from the 'Digearth' collection, touching upon concepts like [[Time]], [[Energy]], [[Memory]], and [[Digital Earth]]."

if not OVERVIEW_FILE.exists():
    OVERVIEW_FILE.write_text("# Overview\n\n", encoding="utf-8")

ov_content = OVERVIEW_FILE.read_text(encoding="utf-8")
if overview_update not in ov_content:
    OVERVIEW_FILE.write_text(ov_content + "\n\n" + overview_update, encoding="utf-8")

print("Local batch ingest completed successfully.")
