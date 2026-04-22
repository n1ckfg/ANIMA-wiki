# Architecture: LLM Wiki Agent

LLM Wiki Agent is a local-first, agent-driven knowledge management system. It uses an LLM agent (like Gemini CLI, Claude Code, or Codex) to autonomously ingest, synthesize, and interlink markdown documents into a structured, compounding wiki.

## Core Principles

- **Markdown-First & Local:** The entire database consists of plain text Markdown files stored locally. No web servers or traditional databases are used.
- **Agent-Driven Automation:** Instead of manual cross-referencing, the LLM agent handles creating pages, summarizing content, tagging, linking, and maintaining the index.
- **Agent Schema Configs:** The agent's behavior and workflows are defined by markdown schema files (`GEMINI.md`, `CLAUDE.md`, or `AGENTS.md`) rather than complex application code.
- **Immutable Sources vs. Mutable Wiki:** Source documents are dropped into `raw/` and never modified. The agent exclusively owns and maintains the `wiki/` directory.

## Directory Structure

```text
llm-wiki-agent/
├── raw/                  # Immutable source documents (inputs)
├── wiki/                 # The managed knowledge base (outputs)
│   ├── index.md          # Catalog of all pages; updated on every ingest
│   ├── log.md            # Append-only chronological record of all operations
│   ├── overview.md       # Living, agent-maintained synthesis of all sources
│   ├── sources/          # Summaries and key claims of ingested raw files
│   ├── entities/         # Auto-created pages for people, organizations, etc.
│   ├── concepts/         # Auto-created pages for ideas, theories, frameworks
│   └── syntheses/        # Saved responses from complex queries
├── graph/                # Visual knowledge graph assets
│   ├── graph.json        # Cached node/edge data
│   └── graph.html        # Self-contained vis.js interactive visualization
└── tools/                # Standalone Python utility scripts
    ├── health.py         # Fast structural integrity checks (no LLM)
    ├── lint.py           # Content quality and semantic checks (uses LLM)
    ├── build_graph.py    # Generates graph.json and graph.html
    └── pdf2md.py / files_to_md.py  # Utilities to convert files to markdown
```

## Workflows

The system operates on specific workflows triggered by natural language or commands to the agent:

1. **Ingest (`ingest <file>`)**
   - **Process:** The agent reads the source file, existing index, and overview. It generates a summary page in `wiki/sources/`, auto-creates any new entity or concept pages, and flags any contradictions with existing knowledge.
   - **Side Effects:** Updates `wiki/index.md`, refines `wiki/overview.md`, appends to `wiki/log.md`, and runs post-ingest link validation.

2. **Query (`query: <question>`)**
   - **Process:** The agent consults `wiki/index.md` to identify relevant pages, reads them, and synthesizes an answer with citations.
   - **Side Effects:** The user can opt to save the synthesized answer into `wiki/syntheses/`.

3. **Health (`health`)**
   - **Process:** Runs `tools/health.py` for structural checks.
   - **Details:** Zero LLM calls. Validates index sync, log coverage, and flags empty/stub files. Intended to be run frequently to maintain structural integrity.

4. **Lint (`lint`)**
   - **Process:** A deeper semantic analysis of the wiki.
   - **Details:** Uses the LLM to find orphan pages, broken links, conflicting information, and missing entity pages. Recommended to run periodically (e.g., every 10-15 ingests).

5. **Graph (`build graph`)**
   - **Process:** Generates a visual map of the wiki using `tools/build_graph.py`.
   - **Details:** Parses deterministic `[[wikilinks]]` and infers semantic relationships, clustering topics using community detection. Outputs to `graph/graph.html`.

## Integration & Extensions

- **Document Ingestion Layer:** External files (PDFs, Word docs, arXiv links) must be converted to Markdown before ingestion. Utility scripts (`pdf2md.py` via tools like PyMuPDF4LLM or Marker) handle this preprocessing step into the `raw/` folder.
- **Obsidian Compatibility:** The output `wiki/` directory is natively compatible with Obsidian. The agent uses standard `[[wikilinks]]` and YAML frontmatter, allowing the generated knowledge base to be seamlessly integrated into personal Obsidian vaults.
