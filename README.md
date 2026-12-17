# HR & IT Helpdesk Agent (Prototype)

A beginner-built HR/IT helpdesk assistant prototype using Python and Streamlit.

## Current status

This repository is a **prototype**, not yet a completed GoAified assignment. It currently includes:
- Streamlit chat interface
- Sample HR and IT policy documents
- Basic keyword-based retrieval with source filenames
- Basic scope and prompt-injection checks
- Five starter unit tests

## Requirements not yet implemented

The internship assignment screenshot asks for a GitHub repository with README, test results and a voice interface. Confirm the full assignment brief before claiming completion. This starter still needs:
- True retrieval-augmented generation (RAG), such as embeddings + vector search
- MCP server integration
- PostgreSQL-backed employee leave data
- Stronger, tested privacy and prompt-injection guardrails
- Microphone input and an integrated spoken-response interface
- At least 10 documented test questions with actual observed results
- A recorded Loom walkthrough

## Run locally (Windows PowerShell)

1. Install Python 3.10 or newer.
2. Open PowerShell in this folder.
3. Create a virtual environment:

   ```powershell
   py -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

4. Install dependencies:

   ```powershell
   pip install -r requirements.txt
   ```

5. Start the app:

   ```powershell
   streamlit run app.py
   ```

6. Run starter tests in a second terminal:

   ```powershell
   python -m unittest discover -s tests -v
   ```

## Safety and privacy

- Only use synthetic/demo employee records.
- Never upload real employee data, credentials, API keys, or private documents.
- Do not claim test results until you have run the tests and observed the output.
- Sample policies are illustrative and are not legal or employer-specific advice.
