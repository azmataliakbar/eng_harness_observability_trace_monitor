# B2B GIAIC Pakistan Railway Shalimar Express Observability Loop

## 🎯 Project Goal
To manage a real-world, state-driven, 100% autonomous Pakistan Railway ticket booking and Observability-gated budget contract lifecycle. Zia Khan (Shalimar Express Passenger) requests a premium Air-Conditioned Parlor (AC Parlor) reservation from Karachi to Lahore on the historic Shalimar Express train (timings: 06:00 AM to 11:00 PM) for the exact ticket price of **Rs. 15,000** (including free breakfast, lunch, and evening tea). Wahiba Kiran (the Pakistan Railway Ticketing Bot) programmatically intercepts the transaction under our **Outer Harness** and executes our **Observability** checks: she automatically compiles and writes step-by-step API token cost metrics to **`observability_trace.json`**, calculating the running cost of the run (Rs. 35.00 for Turn 2, and Rs. 125.00 for Turn 4). The harness enforces a strict safety **Cost Guardrail of Rs. 1,000.00** to prevent any runaway loops. GIAIC's Senior Station Master manually reviews, verifies the running budget and AC Parlor seats, and delivers the pre-paid ticket contract for signature. Zia signs the final contract via his **`I_AGREE`** token, programmatically compiling and writing GIAIC's certified **`shalimar_ticket.json`** (**Typed Output**) on disk!

> ✦ **"This project is a supremely clever and thoughtful demonstration of Sir Zia's pedagogical direction!"**

---

## 🔬 Symmetrical Sledgehammer Logic: B2B Customer Price vs. Background AI Computation Payments

When passenger **Zia Khan** books his Shalimar Express ticket, he pays a fixed ticket price of **Rs. 15,000**. He sees a simple, polite Ticketing Bot. 

However, in the background, the **Pakistan Railway Ticketing Bot (Wahiba)** is actually calling an advanced Large Language Model (Gemini AI) to process the natural language of Zia's emails, make state-driven decisions, and write files. **Pakistan Railway pays a background computational/API service fee to the AI provider** for every step of this automated journey.

Here is the exact background payment and execution sequence:

*   🎟️ **The Customer's Payment**: 
    *   **Zia Khan Pays**: **Rs. 15,000** for his premium AC Parlor ticket (which covers his seat from Karachi to Lahore, free breakfast, lunch, and evening tea).
*   🖥️ **The Railway's AI Computation Payments (Observability Trace)**:
    *   **Turn 1: Initial Seat Search & Route Parsing ➔ Cost: Rs. 35.00**
        *   *What Pakistan Railway pays the AI service for*: Wahiba's bot calls Gemini to read Zia's email, extract his name, destination (Karachi to Lahore), and time (06:00 AM to 11:00 PM), search the active seat database, and output the structured data.
        *   *Observability Trace*: Logs `Rs. 35.00` to `observability_trace.json`.
    *   **Turn 3: Gourmet Menu Customization & Restaurant Service ➔ Cost: Rs. 125.00**
        *   *What Pakistan Railway pays the AI service for*: When Zia requests extra restaurant services, the bot must perform a much more complex AI task: analyzing the custom food catalog, recalculating menu variables, checking dietary guidelines, and updating the state spine. Because this takes higher token usage, the AI service fee is larger.
        *   *Observability Trace*: Logs `Rs. 125.00` to `observability_trace.json` (Total combined AI cost: **Rs. 160.00**).
    *   🛡️ **The Rs. 1,000.00 Cost Guardrail (Safety Gating)**:
        *   To prevent the AI agent from getting stuck in an infinite loop (e.g., if it keeps trying to find a seat that doesn't exist and continuously queries the AI server, accumulating massive background bills), Pakistan Railway enforces a hard **Cost Guardrail of Rs. 1,000.00**.
        *   If the background AI process cost ever reaches **Rs. 1,000.00**, the outer harness immediately kills the process, protecting Pakistan Railway from runaway financial bills!
*   🤖 **Symmetrical Unattended Automation & Reworking**:
    *   The entire sequence runs in the background **without a single human operator typing**.
    *   When the bot detects Zia's complex custom request, it automatically **Escalates** the file to the Station Master.
    *   If any check fails, the system automatically **re-works** the request, updates the secure checkpoint baseline, and coordinates the emails until passenger Zia is 100% satisfied and signs with `I_AGREE`!

---

## ⚙️ Harness Engineering Core Definitions Applied

*   **Harness**: Everything around the model that turns it into an agent: tools, rules, permissions, checks, and logs.
*   **Inner harness**: The harness parts the model's maker builds in: native tool calling, safety layers, the context window.
*   **Outer harness**: The harness parts you build or configure: permissions, hooks, checks, logs (the core of this project!).
*   **Guardrail**: A hard limit on what the agent may do, enforced by the harness, not by asking nicely (GIAIC's Rs. 1,000.00 maximum cost threshold).
*   **Blast radius**: How much damage an action could do if it goes wrong. A big blast radius means a strict rule.
*   **Permission rule**: A written rule that allows, asks about, or denies one kind of action.
*   **Hook**: Code that the harness runs automatically at a set moment: before a tool runs, after an edit, at the end.
*   **Sandbox**: A sealed space to work in. What happens inside cannot damage what is outside.
*   **Verification gate**: A check the work must pass before it counts as done. A command, not an opinion.
*   **Typed output**: Output in a fixed, machine-checkable shape (for example JSON with named fields), so code can validate it (`shalimar_ticket.json`).
*   **Observability**: Being able to see what the agent did and why, after the fact: logs, traces, and cost records.
*   **Trace**: The recorded step-by-step story of one run: every tool call, every result (`observability_trace.json`).
*   **Checkpoint**: A saved good state that a run can roll back to or resume from.
*   **The ratchet**: The habit of turning every mistake into a permanent harness fix, so it can never happen again.
*   **Failure class**: Which kind of thing went wrong: the agent didn't know, wasn't stopped, wasn't checked, or planned badly.
*   **AX (Agent Experience)**: Designing the harness from the agent's point of view: tools, docs, and errors the agent can actually use.
*   **Tool poisoning**: An attack hidden inside a tool's description or metadata, instead of in content the agent reads.

---

## 📝 Symmetrical 8-Turn Tenancy Chronology

Here is the exact step-by-step chronology of the emails exchanged autonomously between GIAIC and GIAIC's Ticketing Bot:

*   👦 **Turn 1 (Zia ➡️ Wahiba at 10:13 PM)**:
    *   Zia submits the Pakistan Railway booking request brief #PKR-SHALIMAR-5503 for an AC Parlor reservation on the Shalimar Express from Karachi to Lahore for Rs. 15,000.
*   👸 **Turn 2 (Wahiba ➡️ Zia at 10:14 PM)**:
    *   Wahiba's outer harness searches seat availability, auto-approves the AC Parlor class, compiles and logs the initial seat search trace to **`observability_trace.json`** (Rs. 35.00 cost), and emails Zia the initial booking trace report.
*   👦 **Turn 3 (Zia ➡️ Wahiba at 10:14 PM)**:
    *   Zia confirms the train itinerary with **`CONFIRM_ITINERARY`** and requests to enable the extra restaurant menu service.
*   👸 **Turn 4 (Wahiba ➡️ Zia at 10:16 PM)**:
    *   Wahiba's outer harness processes the restaurant service, logs the second trace step to **`observability_trace.json`** (Rs. 125.00 cost), and escalates the file to the Senior Station Master for manual review.
*   👦 **Turn 5 (Zia ➡️ Wahiba at 10:17 PM)**:
    *   Zia confirms he is standing by and waiting for manual review.
*   👸 **Turn 6 (Wahiba ➡️ Zia at 10:18 PM)**:
    *   Wahiba (acting as the **Senior Station Master**) manually verifies GIAIC's running budget (Rs. 125.00 is well below Rs. 1,000 limit), updates GIAIC's safe budget checkpoint baseline, and delivers the final premium ticket contract requesting his signature.
*   👦 **Turn 7 (Zia ➡️ Wahiba at 10:20 PM)**:
    *   Zia signs the contract by replying with exactly: **`I_AGREE`**!
*   👸 **Turn 8 (Wahiba ➡️ Zia at 10:21 PM)**:
    *   Wahiba receives GIAIC's signature, validates the `I_AGREE` token, programmatically compiles and writes Zia's certified **`shalimar_ticket.json`** locally, and closes the ticketing loop as `APPROVED_CLOSED`!

---

## 🚀 Running GIAIC's Secure Railway Observability Loop

To run GIAIC's secure railway observability loop on your local machine, open your PowerShell window and run these commands:

```powershell
cd C:\Projects\eng_harness\observability_trace_monitor
python run_harness_loop.py
```

---

## 🔬 Symmetrical Educational Takeaway: Simple Pedagogical Concept

This project represents the premier introduction to Pakistan Railway ticket booking and Observability-gated budget contract lifecycles. For colleagues and students, it teaches how complex enterprise budgets, safe cost limits, trace logs, and final budget releases can be fully audited and resolved unattended. The loop does not let the bot run infinitely—it elegantly logs token metrics, enforces a **Cost Guardrail**, enables draft approvals, captures secure digital signatures (`I_AGREE`), and programmatically triggers contract activation in minutes with absolute safety!
