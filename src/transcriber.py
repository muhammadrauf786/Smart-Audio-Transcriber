"""
Day 010 - Smart Audio Transcriber
src/transcriber.py

Uses OpenAI Whisper API to transcribe audio and GPT-4o-mini to format it.
"""

import os
import sys
from pathlib import Path
from typing import List

import openai

def get_client() -> openai.OpenAI:
    key = os.getenv("OPENAI_API_KEY")
    if not key:
        print("Error: OPENAI_API_KEY not set.")
        sys.exit(1)
    return openai.OpenAI(api_key=key)

def transcribe_chunks(chunk_paths: List[Path]) -> str:
    """Sends audio chunks to Whisper API and returns the concatenated raw transcript."""
    client = get_client()
    full_transcript = ""
    
    print("🤖 Transcribing audio with Whisper API...")
    for i, path in enumerate(chunk_paths, 1):
        print(f"  - Transcribing chunk {i}/{len(chunk_paths)}...")
        try:
            with open(path, "rb") as audio_file:
                transcript = client.audio.transcriptions.create(
                    model="whisper-1", 
                    file=audio_file
                )
            full_transcript += transcript.text + " "
        except Exception as e:
            print(f"  ⚠️ Error on chunk {i}: {e}")
            
    return full_transcript.strip()

def format_transcript(raw_text: str) -> dict:
    """Uses LLM to inject punctuation, format as paragraphs, and summarize."""
    client = get_client()
    
    if not raw_text:
        return {"transcript": "", "summary": ""}
        
    prompt = (
        "I have a raw transcript from an audio file. Please do the following:\n"
        "1. Fix any obvious missing punctuation and capitalization.\n"
        "2. Break it into readable paragraphs.\n"
        "3. Provide a 3-bullet point summary at the very top under the heading '### Summary'.\n\n"
        f"RAW TRANSCRIPT:\n{raw_text}"
    )
    
    print("✨ Formatting transcript and generating summary...")
    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "You are a professional audio transcriber and editor."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.2,
            max_tokens=2500
        )
        return {"transcript": response.choices[0].message.content.strip(), "summary": "Done"}
    except Exception as e:
        print(f"Error formatting transcript: {e}")
        return {"transcript": raw_text, "summary": "Failed"}
