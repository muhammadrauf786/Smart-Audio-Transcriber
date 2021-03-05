# Product Requirements Document (PRD)

**Project Title:** Day 010 - Smart Audio Transcriber
**Category:** Python - AI-Assisted OS & File Automation
**Target Audience:** Journalists, Podcasters, Content Creators.

## 1. Executive Summary & Objective
The "Smart Audio Transcriber" provides a completely localized (or API-driven) way to convert `.mp3` and `.wav` files into highly accurate text transcripts. It goes a step further by using the LLM to inject proper punctuation, identify separate speakers (diarization inference), and generate a 3-bullet summary of the audio file.

## 2. Core Features & Capabilities
- **Audio Processing:** Uses `pydub` or `ffmpeg` to compress and chunk large audio files into API-acceptable sizes (e.g., < 25MB).
- **Transcription API:** Uses OpenAI's Whisper API (via `AI_Core_Utilities`) to transcribe the audio chunks.
- **Smart Formatting:** The LLM reformats the raw text block into readable paragraphs with timestamps and a high-level summary.
- **Format Export:** Outputs the transcript in `.txt`, `.md`, and `.srt` (subtitle) formats.

## 3. Technical Specifications & Architecture
- **Language:** Python 3.9+
- **Paradigm:** OOP and procedural mix. Heavy reliance on temporary file management.
- **Argument Parsing:** `sys.argv`.
- **Dependencies:** `python-dotenv`, `openai`, `pydub` (requires ffmpeg installed on OS).

### 3.1 Required Directory Structure
```text
Day_010_Smart_Audio_Transcriber/
├── Day_010_Smart_Audio_Transcriber_PRD.md
├── README.md
├── requirements.txt
├── .gitignore
├── LICENSE
├── src/
│   ├── __init__.py
│   ├── audio_chunker.py
│   ├── transcriber.py
│   └── main.py
└── tests/
    ├── __init__.py
    └── test_audio.py
```

## 4. Organic Git & Anti-Bot Strategy
- **README Style:** "Content Creator" style. Focuses heavily on the benefits and formats (SRT generation).
- **Commit Strategy (Backdating Script):**
  - **Commit 1:** Message: `Initialize Audio Transcriber repo`.
  - **Commit 2:** Message: `Add pydub chunking logic for large mp3 files`.
  - **Commit 3:** Message: `Integrate Whisper API and SRT formatting`.

## 5. Security & Edge Cases
- **Missing FFmpeg:** `pydub` silently fails or throws obscure errors if `ffmpeg` is missing. The script must preemptively check if `ffmpeg` exists in the system PATH before executing.
- **Temp File Cleanup:** Ensure all chunked `.wav` files are securely deleted from the `%TEMP%` directory after successful transcription, even if the script crashes midway.
