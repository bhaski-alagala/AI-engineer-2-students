# 🚀 Chapter 6: Twenty real projects

**The AI (Artificial Intelligence) runs on your laptop, a VM (Virtual Machine) or a model service. Your Android phone is usually the screen.** Starter code and lab steps for all 20 are in [labs](labs/) and Chapter 9.

**For each one:** draw it → build small → test wrong input → write a README → demo.

## 🟢 Project 1: Hello AI chat
| | |
|---|---|
| What it does | Sends a question, shows the answer |
| Daily life use | Ask how to boil rice or what a command means |
| 💻 Laptop | Terminal |
| 📱 Android | Phone question box in the browser |
| Job skill | Keys and endpoints |

## 🟢 Project 2: Story maker
| | |
|---|---|
| What it does | Writes a story from a name and theme |
| Daily life use | Bedtime story for a child |
| 💻 Laptop | Terminal or browser |
| 📱 Android | Phone question box |
| Job skill | Prompt testing |

## 🟢 Project 3: Quiz generator
| | |
|---|---|
| What it does | Turns a topic into questions |
| Daily life use | Revise before an interview |
| 💻 Laptop | Save questions to a file |
| 📱 Android | Ask and read in browser |
| Job skill | Checking output format |

## 🟢 Project 4: Translator buddy
| | |
|---|---|
| What it does | Changes text between languages |
| Daily life use | Message a neighbour; verify important text |
| 💻 Laptop | Paste text in browser |
| 📱 Android | Copy a message into the phone box |
| Job skill | Quality checks |

## 🟢 Project 5: Email drafter
| | |
|---|---|
| What it does | Writes a draft from short points |
| Daily life use | Leave request or follow-up |
| 💻 Laptop | Edit, then paste into mail |
| 📱 Android | Copy draft into mail app |
| Job skill | Human approval |

## 🟢 Project 6: Spam sorter
| | |
|---|---|
| What it does | Labels messages spam or not |
| Daily life use | Keep junk away from the inbox |
| 💻 Laptop | Python script on sample mail |
| 📱 Android | Web page showing labels |
| Job skill | Data and accuracy |

## 🟢 Project 7: Photo sorter
| | |
|---|---|
| What it does | Groups pictures by content |
| Daily life use | Find receipts or family photos |
| 💻 Laptop | Sort a copied folder |
| 📱 Android | Upload through a web page |
| Job skill | Storage and privacy |

## 🟡 Project 8: Notes summarizer
| | |
|---|---|
| What it does | Shortens long notes |
| Daily life use | Review a class or a change plan |
| 💻 Laptop | Read a text file |
| 📱 Android | Paste notes in browser |
| Job skill | Cost and limits |

## 🟡 Project 9: Homework hint bot
| | |
|---|---|
| What it does | Gives hints before answers |
| Daily life use | Help a child practise maths |
| 💻 Laptop | Browser chat |
| 📱 Android | Same web page |
| Job skill | Guardrails |

## 🟡 Project 10: Ask-my-PDF
| | |
|---|---|
| What it does | Finds answers in a document with the page |
| Daily life use | Search an appliance manual or backup runbook |
| 💻 Laptop | Index PDFs on laptop |
| 📱 Android | Ask through a web page |
| Job skill | Indexing and backup |

## 🟡 Project 11: Meeting notes maker
| | |
|---|---|
| What it does | Turns recorded speech into actions |
| Daily life use | Family plan or team meeting, with consent |
| 💻 Laptop | Process an audio file |
| 📱 Android | Record, then upload |
| Job skill | Retention of recordings |

## 🟡 Project 12: Disk doctor
| | |
|---|---|
| What it does | Explains disk usage |
| Daily life use | Know why a laptop is full |
| 💻 Laptop | Run read-only disk commands |
| 📱 Android | View the report; it does not scan the phone |
| Job skill | Monitoring |

## 🟡 Project 13: Log explainer
| | |
|---|---|
| What it does | Explains an error in plain words |
| Daily life use | Understand a failed backup job |
| 💻 Laptop | Feed a cleaned log |
| 📱 Android | Paste a short cleaned line |
| Job skill | Troubleshooting |

## 🟡 Project 14: To-do MCP server
| | |
|---|---|
| What it does | Lets AI add and list tasks using MCP (Model Context Protocol) |
| Daily life use | Shopping and bill reminders |
| 💻 Laptop | MCP app on laptop |
| 📱 Android | Needs a web front end |
| Job skill | Integrations |

## 🔴 Project 15: Home lab status agent
| | |
|---|---|
| What it does | Collects health facts and reports |
| Daily life use | Morning check of servers |
| 💻 Laptop | Scheduled script |
| 📱 Android | Receive an ntfy alert |
| Job skill | Observability |

## 🔴 Project 16: Docker helper
| | |
|---|---|
| What it does | Suggests fixes and asks before restart |
| Daily life use | Recover a home media service |
| 💻 Laptop | Command line |
| 📱 Android | Approval page over VPN (Virtual Private Network) |
| Job skill | Access control |

## 🔴 Project 17: Code review agent
| | |
|---|---|
| What it does | Comments on changed code |
| Daily life use | Catch mistakes before sharing a script |
| 💻 Laptop | Run on a Git diff |
| 📱 Android | Read comments on GitHub |
| Job skill | Change management |

## 🔴 Project 18: Research team
| | |
|---|---|
| What it does | One agent writes, another checks sources |
| Daily life use | Compare two laptops before buying |
| 💻 Laptop | Terminal or web |
| 📱 Android | Read the report |
| Job skill | Tracing and cost |

## 🔴 Project 19: Agent scorecard
| | |
|---|---|
| What it does | Tests answers against expected results |
| Daily life use | Check a helper before the family relies on it |
| 💻 Laptop | Run 20 test cases |
| 📱 Android | View the score page |
| Job skill | Evaluation |

## 🏆 Project 20: Class helpdesk
| | |
|---|---|
| What it does | Answers from class documents with approvals |
| Daily life use | Students ask lab questions any time |
| 💻 Laptop | Host on the lab VM |
| 📱 Android | Browser on class Wi-Fi |
| Job skill | Running a whole service |

## ⏰ Worked example: personal life reminder
```mermaid
flowchart LR
  Y[You type: call mom in 30 minutes] --> L[LLM extracts time and task] --> C{You approve?}
  C -- Yes --> N[ntfy service] --> A[📱 Android alert]
  N --> B[💻 Laptop browser alert]
```
**LLM** means Large Language Model. Setup steps are in [apps](apps/).

---
<p align="center"><sub>Prepared by Bhaskar</sub></p>
