# Graph Insights Report — 2026-04-21

## Health Summary
- **374** nodes, **460** edges (1.23 edges/node — ⚠️ warning)
- **40** orphan nodes (10.7%) — target: <10%
- **78** communities
- Link density: 0.0066

## 🔴 Orphan Nodes (40 pages, 10.7%)
These pages have zero graph connections. Consider adding [[wikilinks]]:
- `concepts/ActualReality`
- `concepts/BlackHoles`
- `concepts/Commerce`
- `concepts/DigitalEarth`
- `concepts/EventHorizon`
- `concepts/GenerationX`
- `concepts/HumanNature`
- `concepts/NomadicArchitecture`
- `concepts/RationalMind`
- `concepts/SpeedofLight`
- `concepts/WebDesign`
- `entities/AlbertEinstein`
- `entities/AndreBreton`
- `entities/DigitalEarth`
- `entities/HenryFord`
- `entities/JesusChrist`
- `entities/KarlMarx`
- `entities/MaxErnst`
- `entities/StephenHawking`
- `entities/SunsetBoulevard`
- `entities/VancouverSun`
- `sources/000000`
- `sources/02816`
- `sources/17_270`
- `sources/18_269`
- `sources/19_268`
- `sources/1_286`
- `sources/1_813`
- `sources/20Apr90`
- `sources/21Mar87`
- `sources/21Oct90`
- `sources/23Aug86`
- `sources/23Dec89`
- `sources/27Apr95`
- `sources/28Jun86`
- `sources/28Mar87`
- `sources/29Jun87`
- `sources/29aJun87`
- `sources/2_285`
- `sources/2_812`

## 🟡 God Nodes (Hub Pages)
These nodes carry disproportionate connectivity (degree > μ+2σ). Verify they are comprehensive:

| Node | Degree | % of Edges | Community |
|---|---|---|---|
| `overview` | 48 | 5.2% | 33 |
| `entities/OliverHockenhull` | 47 | 5.1% | 74 |
| `entities/ANIMA` | 35 | 3.8% | 60 |
| `concepts/Time` | 25 | 2.7% | 6 |
| `entities/WebWeavers` | 15 | 1.6% | 60 |
| `entities/ArtWorld` | 12 | 1.3% | 60 |
| `entities/DerekDowden` | 12 | 1.3% | 75 |

## 🟡 Fragile Bridges
Community pairs connected by only 1 edge — one deleted link breaks them:
- Community 0 ↔ Community 6 via `sources/4B` → `concepts/Memory`
- Community 6 ↔ Community 19 via `sources/08nov91` → `concepts/Time`
- Community 6 ↔ Community 34 via `sources/01Nov92` → `concepts/Time`
- Community 6 ↔ Community 53 via `sources/008` → `concepts/Time`
- Community 15 ↔ Community 33 via `overview` → `concepts/Web`
- Community 33 ↔ Community 34 via `overview` → `concepts/Reality`
- Community 33 ↔ Community 53 via `overview` → `concepts/Communication`
- Community 33 ↔ Community 69 via `overview` → `concepts/Consumption`
- Community 60 ↔ Community 74 via `sources/webweavers` → `entities/OliverHockenhull`
- Community 66 ↔ Community 74 via `sources/war` → `entities/OliverHockenhull`

## 🟢 Community Overview

| Community | Nodes | Key Members |
|---|---|---|
| 0 | 9 | concepts/Mother, sources/4D, sources/4, sources/4B, concepts/Feet, … |
| 1 | 2 | concepts/Loss, sources/51_236 |
| 2 | 2 | concepts/Connection, sources/32_255 |
| 3 | 1 | concepts/NomadicArchitecture |
| 4 | 3 | sources/5, concepts/Colour, concepts/Music |
| 5 | 3 | concepts/Image, sources/0000000, sources/0000000x |
| 6 | 44 | concepts/Time, concepts/Space, concepts/Memory, sources/1, sources/1837, … |
| 7 | 3 | sources/009, concepts/Fear, concepts/Hollywood |
| 8 | 1 | concepts/ActualReality |
| 9 | 1 | concepts/RationalMind |
| 10 | 2 | concepts/Palms, sources/14-273 |
| 11 | 1 | concepts/BlackHoles |
| 12 | 1 | concepts/DigitalEarth |
| 13 | 1 | concepts/SpeedofLight |
| 14 | 3 | concepts/Death, sources/48_239, sources/47_240 |
| 15 | 7 | concepts/Web, sources/1-813, sources/001aa, concepts/Community, concepts/Technology, … |
| 16 | 3 | sources/05nov87, concepts/Nowness, concepts/Pleasure |
| 17 | 1 | concepts/Commerce |
| 18 | 2 | concepts/Design, sources/13-274 |
| 19 | 7 | sources/08nov91, sources/13dec91, concepts/Thought, concepts/Pre-Thought, concepts/End, … |
| 20 | 2 | concepts/Purchase, sources/33_254 |
| 21 | 1 | concepts/EventHorizon |
| 22 | 2 | concepts/Reflection, sources/40_247 |
| 23 | 1 | concepts/GenerationX |
| 24 | 1 | concepts/WebDesign |
| 25 | 3 | sources/49_238, concepts/Dust, concepts/Decay |
| 26 | 1 | concepts/HumanNature |
| 27 | 18 | sources/12sep92, concepts/Energy, concepts/Life, concepts/Cost, sources/04jul92, … |
| 28 | 1 | sources/23Dec89 |
| 29 | 2 | concepts/Philosophy, sources/4_283 |
| 30 | 3 | concepts/Utopia, sources/00000, sources/001a |
| 31 | 2 | sources/15-272, concepts/Control |
| 32 | 2 | concepts/Magnification, sources/12-275 |
| 33 | 31 | overview, concepts/Cybernetics, sources/syntacticaltools, concepts/Hypermedia, entities/JeffBerryman, … |
| 34 | 22 | concepts/Reality, concepts/Models, sources/04aug91, sources/06mar87, concepts/Perception, … |
| 35 | 3 | sources/001bb, concepts/Attention, concepts/Software |
| 36 | 1 | sources/02816 |
| 37 | 1 | sources/17_270 |
| 38 | 1 | sources/18_269 |
| 39 | 3 | sources/3A, concepts/Sound, concepts/Silence |
| 40 | 2 | concepts/Fingers, sources/16-271 |
| 41 | 4 | sources/3_lovers_823, concepts/Desire, concepts/Formlessness, concepts/Lust |
| 42 | 6 | concepts/Knowledge, sources/3_284, concepts/Unknowing, sources/39_248, sources/38_249, … |
| 43 | 1 | sources/21Mar87 |
| 44 | 2 | sources/4_810, concepts/Connectivity |
| 45 | 1 | sources/20Apr90 |
| 46 | 1 | sources/1_813 |
| 47 | 1 | sources/28Mar87 |
| 48 | 1 | sources/23Aug86 |
| 49 | 1 | sources/29Jun87 |
| 50 | 1 | sources/28Jun86 |
| 51 | 2 | concepts/Support, sources/50_237 |
| 52 | 1 | sources/2_285 |
| 53 | 18 | sources/03dec91, sources/11oct91, concepts/Spirit, sources/02May90, sources/08sep88, … |
| 54 | 1 | sources/27Apr95 |
| 55 | 2 | sources/10-277, concepts/Hands |
| 56 | 1 | sources/000000 |
| 57 | 1 | sources/29aJun87 |
| 58 | 1 | sources/1_286 |
| 59 | 1 | sources/19_268 |
| 60 | 33 | entities/ANIMA, entities/WebWeavers, entities/ArtWorld, concepts/VirtualCommunities, entities/ATLAS, … |
| 61 | 1 | sources/2_812 |
| 62 | 1 | sources/21Oct90 |
| 63 | 3 | concepts/Disappearance, sources/17-270, sources/44_243 |
| 64 | 1 | entities/StephenHawking |
| 65 | 1 | entities/MaxErnst |
| 66 | 15 | entities/WesternFront, entities/HankBull, entities/ChickRice, sources/about-hank, entities/PaulVirilio, … |
| 67 | 1 | entities/SunsetBoulevard |
| 68 | 1 | entities/AndreBreton |
| 69 | 13 | concepts/Revolution, concepts/Consumption, sources/002b, sources/0000, concepts/Labor, … |
| 70 | 1 | entities/VancouverSun |
| 71 | 1 | entities/DigitalEarth |
| 72 | 1 | entities/JesusChrist |
| 73 | 1 | entities/KarlMarx |
| 74 | 35 | entities/OliverHockenhull, concepts/InformationTheory, sources/one, concepts/Neoplatonism, entities/AnthonyWilden, … |
| 75 | 16 | entities/DerekDowden, entities/ArthurKroker, entities/HowardRheingold, sources/informationgarden, sources/makingart, … |
| 76 | 1 | entities/AlbertEinstein |
| 77 | 1 | entities/HenryFord |

## 🟠 Phantom Hubs (referenced but non-existent pages)
These pages are referenced by 2+ existing pages but don't exist yet.
They represent strong page creation signals — prioritize by reference count:

| Page Name | References | Referenced By |
|---|---|---|
| `[[Digital Earth]]` | 7 | concepts/DigitalEarth, entities/DigitalEarth, overview, … |
| `[[NEXUS]]` | 4 | concepts/TelematicArt, overview, sources/netwrk, … |
| `[[Actual Reality]]` | 3 | concepts/ActualReality, sources/07apr90, sources/16aug86 |
| `[[Albert Einstein]]` | 3 | entities/AlbertEinstein, sources/04jul92, sources/12sep92 |
| `[[Karl Marx]]` | 3 | entities/KarlMarx, sources/00000, sources/00000000 |
| `[[Sunset Boulevard]]` | 3 | entities/SunsetBoulevard, sources/0000000, sources/0000000x |
| `[[Nomadic Architecture]]` | 2 | concepts/NomadicArchitecture, sources/1 |
| `[[Rational Mind]]` | 2 | concepts/RationalMind, sources/11aoct91 |
| `[[Black Holes]]` | 2 | concepts/BlackHoles, sources/14apr97 |
| `[[Speed of Light]]` | 2 | concepts/SpeedofLight, sources/04jul92 |
| `[[Event Horizon]]` | 2 | concepts/EventHorizon, sources/14apr97 |
| `[[Generation X]]` | 2 | concepts/GenerationX, sources/000000 |
| `[[Web Design]]` | 2 | concepts/WebDesign, sources/001a |
| `[[Human Nature]]` | 2 | concepts/HumanNature, sources/13aug86 |
| `[[Andre Breton]]` | 2 | entities/AndreBreton, sources/00000 |
| `[[Henry Ford]]` | 2 | entities/HenryFord, sources/00000 |
| `[[Jesus Christ]]` | 2 | entities/JesusChrist, sources/00000 |
| `[[Max Ernst]]` | 2 | entities/MaxErnst, sources/3_lovers_823 |
| `[[Vancouver Sun]]` | 2 | entities/VancouverSun, sources/21Mar87 |
| `[[Stephen Hawking]]` | 2 | entities/StephenHawking, sources/14apr97 |

## Suggested Actions
1. Add wikilinks to top orphan pages (highest potential impact: concepts/ActualReality)
2. Review god nodes for stub content vs. genuine hubs
3. Strengthen fragile bridges with cross-references
4. Create pages for top phantom hubs (start with `[[Digital Earth]]` — 7 references)
