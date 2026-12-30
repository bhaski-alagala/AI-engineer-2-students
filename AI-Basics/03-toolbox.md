# 🧰 Chapter 3: AI's toolbox

> **New words:** **RAG** = Retrieval-Augmented Generation · **MCP** = Model Context Protocol · **API** = Application Programming Interface

## 3.1 The robot chef 👩‍🍳
| Part | Kitchen picture | Meaning |
|---|---|---|
| Model | Brain | Decides what to say or do |
| Tool | Knife | One action, such as "read file" |
| Skill | Recipe card | Folder with a `SKILL.md`: instructions, plus optional scripts |
| MCP | Standard plug socket | Open protocol connecting AI apps to tools and data |
| Connector | Cable to the pantry | A ready link to a service (mail, calendar) |
| Plugin | Starter kit | A package that may bundle skills, connectors, commands |
| Memory | Notebook | Saved facts for later |
| Guardrail | Safety lock | Limits and approvals |

Product names differ, so always read that app's documentation.

## 3.2 Skills
`disk-check/SKILL.md`
```markdown
---
name: disk-check
description: Use when someone asks whether a Linux disk is full.
---
1. Run `df -h`.
2. Warn if any disk is above 80%.
3. Never delete files. Only suggest.
```

## 3.3 MCP
```mermaid
flowchart LR
  subgraph H[🖥️ Host: your AI app]
    C[MCP client]
  end
  C <--> S[🔌 MCP server]
  S --> F[📁 Files]
  S --> D[🗄️ Database]
  S --> W[🌐 Web API]
```
| A server offers | Meaning | Example |
|---|---|---|
| Tools | Actions | `create_ticket` |
| Resources | Things to read | A document |
| Prompts | Reusable templates | "Review my code" |

Local servers usually talk over **stdio**; remote ones over **Streamable HTTP**.

## 3.4 Which one do I need?
```mermaid
flowchart TD
  Q{What is missing?} -->|Know-how| S[Skill]
  Q -->|Access to a system| M[Connector or MCP server]
  Q -->|A whole bundle| P[Plugin]
  Q -->|Facts from my documents| R[RAG]
```
⚠️ Install only trusted add-ons. Text from web pages or files can try to trick an agent (**prompt injection**).

---
<p align="center"><sub>Prepared by Bhaskar</sub></p>
