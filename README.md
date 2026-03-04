# Clara AI – Versioned Account Intelligence System

## Overview

This project implements a versioned account intelligence system for Clara AI.

It processes call transcripts (demo and onboarding calls), extracts structured business information, and maintains version-controlled account configurations.

The system supports:

* Structured memo generation
* Agent configuration generation
* Incremental onboarding updates
* Automatic version tracking
* Change logging
* Workflow automation using n8n

---

## Architecture

The system consists of:

### 1. Python Backend (Flask Server)

Responsible for:

* Extracting structured data from transcripts
* Generating memo.json
* Generating agent_spec.json
* Applying onboarding patches
* Maintaining version history

### 2. n8n Workflows

Used for orchestration:

* Demo pipeline
* Onboarding pipeline

### 3. File-Based Versioned Storage

Outputs are stored as:

```
outputs/accounts/<account_id>/
    v1/
    v2/
    v3/
```

Each version contains:

* memo.json
* agent_spec.json
* changes.json (for v2 and above)

---

## Folder Structure

```
clara-demo-v1/
│
├── scripts/
│   ├── server.py
│   ├── extract_demo.py
│   ├── extract_onboarding.py
│   ├── apply_patch.py
│   └── generate_agent.py
│
├── dataset/
│   ├── demo_calls/
│   │   └── demo1.txt
│   └── onboarding_calls/
│       ├── onboarding1.txt
│       └── onboarding2.txt
│
├── outputs/
│   └── accounts/
│
├── workflows/
│   ├── demo_pipeline.json
│   └── onboarding_pipeline.json
│
└── README.md
```

---

## How It Works

### Step 1 – Demo Call (Creates v1)

Input file:

```
dataset/demo_calls/demo1.txt
```

Flow:

* Transcript processed
* Structured memo created
* Agent specification generated
* Saved under:

```
outputs/accounts/VIT_VELLORE/v1/
```

---

### Step 2 – Onboarding Call (Creates v2, v3, etc.)

Input file:

```
dataset/onboarding_calls/onboardingX.txt
```

Flow:

* Extract structured updates (patch)
* Load latest account version
* Apply patch
* Create new version folder
* Generate updated memo and agent spec
* Store changes.json with metadata

Example output:

```
outputs/accounts/VIT_VELLORE/v2/
outputs/accounts/VIT_VELLORE/v3/
```

---

## Versioning Logic

* Versions auto-increment (v1 → v2 → v3)
* Previous versions are never overwritten
* Each update creates a new immutable version
* changes.json records:

  * Timestamp
  * Base version
  * New version
  * Applied patch

---

## How to Run the Project

### 1. Install Dependencies

```
pip install flask
```

---

### 2. Start Flask Server

From project root:

```
python scripts/server.py
```

Server runs at:

```
http://localhost:5000
```

---

### 3. Start n8n (Using Docker)

Example command:

```
docker run -it --rm -p 5678:5678 n8nio/n8n
```

Open in browser:

```
http://localhost:5678
```

---

### 4. Import Workflows

Import from:

```
workflows/demo_pipeline.json
workflows/onboarding_pipeline.json
```

---

### 5. Execute Pipelines

* Run Demo pipeline → creates v1
* Run Onboarding pipeline → creates v2, v3, etc.

---

## Example Output (v3)

### memo.json

```
{
  "account_id": "VIT_VELLORE",
  "business_hours": {
    "start": "09:00",
    "end": "20:00",
    "timezone": "EST"
  },
  "emergency_definition": [
    "Gas leaks"
  ]
}
```

### agent_spec.json

```
{
  "account_id": "VIT_VELLORE",
  "version": "v3",
  "business_hours": {
    "start": "09:00",
    "end": "20:00",
    "timezone": "EST"
  }
}
```

---

## Key Features Implemented

* Structured transcript extraction
* Regex-based update detection
* Dynamic business hour parsing
* Emergency rule updates
* Deep dictionary patching
* Automatic version incrementing
* Change tracking
* Workflow orchestration using n8n
* Clean reproducible folder structure

---

## Design Decisions

* Onboarding updates overwrite existing fields for deterministic behavior
* Versions are immutable once created
* No database required (file-based persistence)
* No hardcoded version numbers
* Workflow JSON exported for reproducibility

---

## Assumptions

* Transcripts are structured English text
* Account ID is provided during onboarding
* Updates are incremental
* File-based storage is sufficient

---

## Possible Improvements

* Merge emergency definitions instead of overwrite
* Add diff detection before creating new version
* Replace regex extraction with LLM-based extraction
* Add automated test cases
* Add validation layer

---

## Conclusion

This project demonstrates:

* Version-controlled account intelligence
* Structured update pipelines
* Automated orchestration
* Reproducible architecture

The system satisfies the assignment requirements for:

* Demo pipeline
* Onboarding update pipeline
* Version management
* Change tracking
* Workflow automation
  
