# Tenx MCP Challenge – Task 3 Documentation

This document describes how I configured, tested, and evaluated my Copilot Agent rules while integrating the Tenx MCP server in VS Code.

---

## 1. What I Did

I created and iteratively refined a global Copilot Agent rules file (`.github/copilot-instructions.md`) to guide how the AI coding agent behaves inside VS Code.

The rules were informed by:
- Boris Cherny’s Claude Code workflow (planning, verification, human-in-the-loop)
- GitHub Copilot best practices (clarification, context awareness, validation)
- VS Code custom instructions guidance (scoped rules, iteration, agent-focused behavior)g

Key changes made to the rules file include:
- Enforcing a **Plan → Act → Verify** workflow before any code changes
- Requiring the agent to **ask clarifying questions** instead of assuming context
- Prioritizing **tool-first behavior** when MCP tools are available
- Adding explicit **confirmation checkpoints** before applying changes
- Treating rules as **living instructions** that can be refined based on observed behavior
- Keeping instructions **high-level and behavioral**, not language-specific

---

## 2. What Worked

Several configurations and approaches worked well during testing:

- **Plan-first behavior**:  
  The agent consistently restated goals and proposed a plan before acting, which reduced premature or unsafe code generation.

- **Tool-first MCP usage**:  
  The agent used MCP tools (e.g., workspace inspection via Pylance MCP) to understand project state instead of guessing.

- **Safe, incremental changes**:  
  The agent proposed small, reversible changes and waited for explicit approval before creating files.

- **Human-in-the-loop control**:  
  Confirmation checkpoints ensured that no files were created or modified without my consent.

- **Verification loop**:  
  The suggested solution was verified by running the generated code (`python main.py`) and confirming correct runtime behavior.

---

## 3. What Didn’t Work (and How I Troubleshot)

Some limitations and challenges were observed:

- **Implicit language inference**:  
  The agent inferred that the project was Python-based due to available Pylance tooling, rather than explicitly asking for confirmation.  
  → This highlighted the importance of reinforcing clarification rules when project context is minimal.

- **Manual confirmation required**:  
  The agent defaulted to *suggesting* files rather than immediately creating them.  
  → While safe, this required explicit follow-up approval to proceed.

- **Environment assumptions**:  
  A minor runtime issue occurred when `logging.DEBUG` was used without importing `logging` in `main.py`.  
  → This was resolved by explicitly importing the standard library module, reinforcing the need for verification and testing.

These challenges were addressed by:
- Reviewing agent responses against the rules
- Running the code locally to verify behavior
- Adjusting expectations and documenting observed limitations instead of forcing automation

---

## 4. Insights Gained

Through testing, I observed that well-defined rules significantly change how an AI agent behaves:

- Rules shift the agent from **answer-first** behavior to **process-first** reasoning.
- Planning and clarification rules reduce hallucinations and unsafe assumptions.
- Tool-first rules increase trust and auditability when working with external systems like MCP.
- Explicit confirmation steps align the agent’s behavior with my intent and expectations.
- Treating rules as evolving artifacts allows continuous improvement of agent reliability.

Overall, the rules helped align the AI agent’s behavior with my thought process, safety requirements, and preferred development workflow.

---

## Submission Notes

- This repository is **public** and contains:
  - The final Copilot Agent rules (`.github/copilot-instructions.md`)
  - This documentation (`README.md`)
  - Supporting artifacts created during testing (`logger.py`, `main.py`)
- The Tenx MCP connection was active throughout the assessment, allowing interactions with the coding agent to be logged automatically.
