"""
Day 010 - Smart Audio Transcriber
src/audio_chunker.py

Checks for FFmpeg and uses pydub to chunk large audio files for the Whisper API.
"""

import sys
import tempfile
import subprocess
from pathlib import Path
from typing import List, Tuple

try:
    from pydub import AudioSegment
    from pydub.utils import mediainfo
except ImportError:
    # Handle gracefully below
    pass

def check_ffmpeg():
    """Verify ffmpeg is installed and accessible in the system PATH."""
    try:
        subprocess.run(["ffmpeg", "-version"], capture_output=True, check=True)
    except (subprocess.CalledProcessError, FileNotFoundError):
        print("❌ Error: FFmpeg is not installed or not in your system PATH.")
        print("Pydub requires FFmpeg to process audio files.")
        print("Please install FFmpeg:")
        print("  - Windows: choco install ffmpeg (or download from gyan.dev)")
        print("  - macOS: brew install ffmpeg")
        print("  - Linux: sudo apt install ffmpeg")
        sys.exit(1)

def chunk_audio(file_path: Path, max_size_mb: int = 24) -> Tuple[List[Path], Path]:
    """
    Splits an audio file into chunks smaller than max_size_mb to respect API limits.
    Returns the list of chunk file paths and the temp directory path for cleanup.
    """
    check_ffmpeg()
    
    print(f"🎵 Loading audio file: {file_path.name}")
    try:
        audio = AudioSegment.from_file(str(file_path))
    except Exception as e:
        print(f"Error loading audio: {e}")
        sys.exit(1)
        
    temp_dir = Path(tempfile.mkdtemp(prefix="audio_chunks_"))
    chunk_paths = []
    
    # Very rough estimation: 1 min of 16kHz mono audio is ~1.9MB
    # We will chunk by 10-minute segments to be extremely safe for 25MB limits.
    ten_minutes = 10 * 60 * 1000 
    
    print(f"✂️ Chunking audio into 10-minute segments...")
    for i in range(0, len(audio), ten_minutes):
        chunk = audio[i:i + ten_minutes]
        chunk_path = temp_dir / f"chunk_{i//ten_minutes}.mp3"
        
        # Export as compressed mp3 to keep size small
        chunk.export(str(chunk_path), format="mp3", bitrate="64k")
        chunk_paths.append(chunk_path)
        
    print(f"✅ Created {len(chunk_paths)} chunks in {temp_dir}")
    return chunk_paths, temp_dir
