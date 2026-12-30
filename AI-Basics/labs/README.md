# 🧪 Labs 1–5

```mermaid
flowchart LR
  P[📱 Phone or 💻 laptop] --> W[web.py] --> I[Instruction + your text] --> L[🧠 LLM: Large Language Model] --> P
```

## Setup
Finish [Chapter 4](../04-build-sdk.md) first. In the same terminal (virtual environment active, three `LLM_` variables set), go to this `labs` folder.

- 💻 **Laptop:** `python cli.py`
- 📱 **Android:** `python web.py`, then open `http://LAPTOP-OR-VM-IP:8092` on the same Wi-Fi.

There is no login or encryption. Use a trusted network, type no private data, and press Ctrl+C when finished.

## The labs
| Lab | Type this | Check | Your challenge |
|---|---|---|---|
| 1. Hello AI chat | What is Linux? | Is it correct and short? | Ask for an example |
| 2. Story maker | A robot, a mango tree, sharing | Is it suitable for children? | Change the story length |
| 3. Quiz generator | Linux file permissions | Are all 5 answers right? | Add difficulty levels |
| 4. Translator buddy | Line 1: Kannada. Line 2: Class starts at ten. | Ask a speaker to check | Add a formal style |
| 5. Email drafter | Ask for leave on Friday for a family event | Any invented facts? | Add a friendly tone |

For each lab: predict, run, check, change one instruction in `projects.py`, restart, and compare.

## Troubleshooting
| Problem | Try |
|---|---|
| `No module named tinyai` | Activate the Chapter 4 environment and run `pip install -e .` in `tinyai-sdk` |
| `KeyError: 'LLM_...'` | Set the three variables in this terminal |
| HTTP 401 | Check your API (Application Programming Interface) key |
| HTTP 404 | Check the base URL (usually ends in `/v1`) and model name |
| Phone cannot connect | Same Wi-Fi, correct IP, firewall allows port 8092 from your network |

## Labs 6–10

```bash
pip install pypdf
mkdir -p docs photos
```
Labs 6 and 8–10 are in the same `cli.py` and `web.py` menu. Restart `web.py` after copying these files. Lab 7 runs on the laptop: copy test photos into `photos`, then `python photo_sort.py`.

| Lab | Try | Check | Challenge |
|---|---|---|---|
| 6. Spam sorter | `claim your free prize` | Test 10 new messages and count mistakes | Add training examples |
| 7. Photo sorter | 5 non-private test photos | Are copies in the right folders? | Add a label |
| 8. Notes summarizer | Class or change-plan notes, under 4000 characters | Compare every fact | Add owners and dates |
| 9. Homework hint bot | `What is 15% of 80?` | Does it hold back the answer? | Try to trick it |
| 10. Ask my PDF | Put a manual in `docs`, ask about it | Open the page and verify | Find a question it misses |

**Android:** labs 6 and 8–10 use the web page. PDFs stay in `docs` on the laptop or VM (Virtual Machine). For lab 7, first copy photos from your phone to the laptop.

⚠️ Lab 7 sends images, and lab 10 sends page text, to your model service. Use only non-private files. Lab 10 uses simple word matching and cannot read scanned pages. Lab 6 has very little training data, so expect mistakes.

## Labs 11–15

```bash
pip install faster-whisper "mcp[cli]<2"
```

| Lab | Run | Check | Challenge |
|---|---|---|---|
| 11. Meeting notes maker | `python meeting.py talk.m4a` | Compare with the recording | Add due dates |
| 12. Disk doctor | Menu 12, type `check` | Compare with `df -h` | Check another path |
| 13. Log explainer | Menu 13, paste a made-up error | Is the advice safe? | Hide usernames too |
| 14. To-do MCP server | `mcp dev todo_server.py` (needs Node.js) | Add, then list a task | Add `complete_task` |
| 15. Home lab status | `python ops.py` | Compare with `df -h` and `uptime` | Schedule it with cron |

**Android:** labs 12 and 13 use the web page (restart `web.py`). For lab 11, record on the phone and copy the file over. Lab 14 is used through an MCP app on the laptop. Lab 15 sends an ntfy alert when `NTFY_TOPIC` is set (see [apps](../apps/)).

⚠️ Record people only with their consent. Lab 11 downloads a speech model on first use, then sends the transcript to your model service. Hiding secrets in lab 13 is basic and can miss things, so paste made-up or cleaned logs only. Labs 12 and 15 report facts without AI and check only the machine they run on.

## Labs 16–20

| Lab | Run | Check | Challenge |
|---|---|---|---|
| 16. Docker helper | `python docker_helper.py` | Does it restart only after `yes`? | Log each restart |
| 17. Code review | `python review.py` inside a Git repository | Is each finding real? | Review one staged file |
| 18. Research team | Put `.txt` notes in `sources`, then `python team.py` | Does each claim appear in the notes? | Add an editor agent |
| 19. Agent scorecard | `python scorecard.py` | Read every FAIL | Add 5 of your own cases |
| 20. Class helpdesk | `python helpdesk.py` or web menu 20 | Is the cited page right? | Offer the FAQ as an MCP tool |

Use practice containers for lab 16. Hiding secrets is basic, so never review files that hold passwords. The lab 19 word check is simple: a wrong sentence can still pass. The web helpdesk logs questions but has no login; FAQ approval happens only in the terminal. Do not type personal information.

---
<p align="center"><sub>Prepared by Bhaskar</sub></p>
