"""
Day 010 - Smart Audio Transcriber
src/main.py

CLI entry point coordinating audio chunking, transcription, and cleanup.
"""

import sys
import shutil
from pathlib import Path
from dotenv import load_dotenv

from .audio_chunker import chunk_audio
from .transcriber import transcribe_chunks, format_transcript

load_dotenv()

def main():
    if len(sys.argv) < 2 or sys.argv[1] in ("-h", "--help"):
        print("Smart Audio Transcriber")
        print("Usage: python -m src <path_to_audio_file>")
        sys.exit(0)
        
    audio_path = Path(sys.argv[1]).resolve()
    if not audio_path.exists() or not audio_path.is_file():
        print(f"Error: File not found - {audio_path}")
        sys.exit(1)
        
    temp_dir = None
    try:
        # 1. Chunk audio
        chunk_paths, temp_dir = chunk_audio(audio_path)
        
        # 2. Transcribe
        raw_text = transcribe_chunks(chunk_paths)
        
        if not raw_text:
            print("❌ Transcription failed or returned empty.")
            sys.exit(1)
            
        # 3. Format and Summarize
        formatted_data = format_transcript(raw_text)
        
        # 4. Save Outputs
        out_name = audio_path.stem
        
        # Save Markdown
        md_file = audio_path.parent / f"{out_name}_transcript.md"
        md_file.write_text(formatted_data["transcript"], encoding="utf-8")
        
        # Save Raw TXT (just in case)
        txt_file = audio_path.parent / f"{out_name}_raw.txt"
        txt_file.write_text(raw_text, encoding="utf-8")
        
        print(f"\n🎉 Done! Saved transcripts to:")
        print(f"  - {md_file.name}")
        print(f"  - {txt_file.name}")
        
    except KeyboardInterrupt:
        print("\n🛑 Process interrupted by user.")
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}")
    finally:
        # Security Edge Case: Temp file cleanup even on crash
        if temp_dir and temp_dir.exists():
            print(f"🧹 Cleaning up temporary files in {temp_dir.name}...")
            shutil.rmtree(temp_dir, ignore_errors=True)

if __name__ == "__main__":
    main()
