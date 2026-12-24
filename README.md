# Secure AI Agent PoC

A local proof of concept for a secure AI document assistant. The agent uses an Ollama model and exposes only a narrowly scoped document retrieval tool. It demonstrates authorization, capability verification, document encryption, key wrapping, and integrity checks before encrypted content is returned to the agent.

## Security Features

- AES-256-GCM encryption for each document
- A unique data encryption key (DEK) for every document
- Key wrapping with a local key-encryption key (KEK)
- EdDSA-signed, short-lived document access capabilities
- Subject and resource checks before decryption
- Authentication of document IDs and versions as associated data
- A document tool that returns access and integrity failures without returning plaintext

## Architecture

- `app.py` provides the command-line entry point and prompts for a subject and questions.
- `agent.py` creates the Ollama-backed LangChain agent and registers the document tool.
- `authorization.py` defines document access policies and issues and verifies capabilities.
- `document_store.py` creates encrypted in-memory seed documents and wrapped DEKs.
- `document_tool.py` enforces the authorization and decryption flow.
- `encryption.py` encrypts and decrypts documents with AES-256-GCM.
- `key_manager.py` generates and persistently stores the KEK.
- `test_security.py` contains focused security checks.

The data flow is:

1. The application identifies the authenticated subject.
2. The agent requests a document by ID.
3. The document tool checks the subject's access policy.
4. The tool issues and verifies a signed capability.
5. The KEK unwraps the DEK.
6. AES-GCM decrypts the document only after authorization succeeds.

## Prerequisites

- Python 3.10 or newer
- Ollama installed and running
- One Ollama model available locally

## Setup

Clone the repository and enter the project directory:

```bash
git clone https://github.com/pradeepkr007/secure-ai-agent-poc.git
cd secure-ai-agent-poc
```

Create and activate a virtual environment:

```bash
python -m venv .venv
source .venv/bin/activate
```

Install the Python dependencies:

```bash
pip install langchain langchain-ollama cryptography pyjwt python-dotenv
```

Install an Ollama model and start Ollama:

```bash
ollama pull qwen3.8:27b
ollama serve
```

Configure the model in `.env`:

```dotenv
MODEL=ollama:qwen3.8:27b
```

Do not commit real secrets or the local key file. `.env` is the only configuration file used by the application for the model setting.

## Run

Start the command-line application:

```bash
python app.py
```

At the prompt, sign in as `alice` or `bob`. Both identities can retrieve only their configured document:

- `alice` can access `project-codex-1`
- `bob` can access `project-metaverse-2`

Example session:

```text
Sign in as (alice / bob): alice

Ask a question: What authentication does Project Codex use?

Answer:
Project Codex uses OAuth 2.0 for API authentication.
```

Enter `exit` or `quit` to stop the application.

## Tests

Run the standalone security checks:

```bash
python test_security.py
```

Run the basic encryption round-trip example:

```bash
python test-encrypt-decrypt.py
```

The checks cover encryption round trips, tampered ciphertext, substituted metadata, authorized access, unauthorized access, and modified or mismatched capabilities.

## Current Data and Policy

Seed documents are encrypted in memory when `build_document_store()` runs. The access policy is currently hard-coded in `authorization.py`:

| Subject | Authorized document |
| --- | --- |
| `alice` | `project-codex-1` |
| `bob` | `project-metaverse-2` |

## Security Status

This repository is a proof of concept, not production-ready security infrastructure.

Known limitations include:

- The `Sign in as` input is a stand-in for real authentication.
- Authorization policies are hard-coded.
- The signing and verification keys are regenerated in process and are not persistently managed.
- `.keys/kek.bin` is local persistent key material and requires OS-level permissions and protection.
- Documents are held in memory rather than in a persistent encrypted store.
- There is no durable audit log, replay protection, key rotation, or secret recovery.
- The application is a local CLI rather than a network-authenticated service.

Before production use, replace the stand-in identity flow with validated authentication, integrate a managed key service or hardware-backed key storage, persist access policies and signed capabilities appropriately, add audit logging and monitoring, and perform a threat model and independent security review.
