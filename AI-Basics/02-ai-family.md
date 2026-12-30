# 👨‍👩‍👧 Chapter 2: The AI family

> **New words:** **ML** = Machine Learning · **Gen AI** = Generative AI · **LLM** = Large Language Model · **RAG** = Retrieval-Augmented Generation

## 2.1 Boxes inside boxes
```mermaid
flowchart TB
  subgraph AI[🌍 AI]
    subgraph ML[📊 Machine Learning]
      subgraph DL[🕸️ Deep Learning]
        G[🎨 Generative AI, including LLMs]
      end
    end
  end
```

## 2.2 Who does what?
| Name | Child-friendly meaning | Example |
|---|---|---|
| 🌍 AI | Any smart-acting software | Chess program |
| 📊 ML | Learns from examples | Price prediction |
| 🕸️ Deep Learning | Many-layered neural networks | Speech recognition |
| 🎨 Gen AI | Makes new text, pictures, sound, code | Drawing generator |
| 📖 LLM | Predicts the next piece of text | Chat models |
| 💬 Assistant | Answers when you ask | "Explain rain" |
| 🤖 AI agent | Model + tools + loop, works toward a goal | Checks disk space and reports |
| 🧭 Agentic AI | Systems that plan and act with more freedom, sometimes as a team | Research, write, review |

## 2.3 Words you will hear
| Word | Picture it as |
|---|---|
| Token | A small LEGO piece of text |
| Prompt | Your instruction |
| Context window | The desk: only what fits can be seen |
| Embedding | A map position for meaning |
| Hallucination | A confident wrong answer |
| Training / Inference | Studying / taking the exam |
| Fine-tuning | Extra coaching |
| Multimodal | Can use text, images or audio |

## 2.4 RAG: an open-book exam
```mermaid
flowchart LR
  Q[❓ Question] --> S[🔎 Search my notes] --> P[📄 Question + pages] --> L[📖 LLM] --> A[✅ Answer with source]
```

## 2.5 The agent loop
```mermaid
flowchart LR
  G[🎯 Goal] --> T[🤔 Think] --> A[🛠️ Act] --> O[👀 Observe] --> C{Done?}
  C -- No --> T
  C -- Yes --> R[📣 Report]
```

## 2.6 How much freedom? (illustration)
```mermaid
xychart-beta
  title "Freedom to act"
  x-axis ["Rules", "Chatbot", "Assistant+tools", "Agent", "Agent team"]
  y-axis "Level" 0 --> 5
  bar [1, 2, 3, 4, 5]
```
More freedom needs more safety checks.

## ✏️ Try it
Is a calculator AI? Is a chatbot an agent? Explain why to a friend.

---
<p align="center"><sub>Prepared by Bhaskar</sub></p>
