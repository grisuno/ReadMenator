# ReadMenator Handbook

Hand-written, offline documentation for humans and agents. The generated
knowledge base lives beside it (`KNOWLEDGE_BASE.md`, `readmenator-agent/`,
`readmenator-wiki/`); this handbook explains the ideas behind it and how to
use it well.

## Reading order

| Audience | Start here | Then |
|---|---|---|
| New user | [Getting started](getting-started.md) | [Concepts](concepts.md), [FAQ](faq.md) |
| Agent | [AGENTS.md](../AGENTS.md) | [MCP](mcp.md), [GraphRAG](graphrag.md), [Memory](memory.md) |
| Contributor | [Architecture](architecture.md) | [Contributing](contributing.md), [ADRs](adr/) |
| Maintainer | [Configuration](configuration.md) | [Deploying Pages](deploy-pages.md) |
| Skeptic | [Engineering showcase](engineering.md) | [Architecture](architecture.md), [ADRs](adr/) |

## Principles

- **Offline by default.** Analysis, rendering, and docs generation never call
  the network. `gh` is a convenience for deployment only.
- **Deterministic.** Same input, same bytes. No timestamps in the machine
  manifests that would break reproducibility.
- **Zero tokens.** No LLM is consulted to extract structure.
- **Free software.** AGPL-3.0. Improvements are meant to be shared back.

## Task recipes

- Analyze a repository: [Getting started](getting-started.md).
- Deploy the gallery to GitHub Pages: [Deploying Pages](deploy-pages.md).
- Wire an agent: [MCP](mcp.md) and [Memory](memory.md).
- Ask questions over the codebase: [GraphRAG](graphrag.md).
- Change the code safely: [Contributing](contributing.md).
