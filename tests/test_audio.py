import sys
from pathlib import Path
from unittest.mock import patch, MagicMock
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from audio_chunker import check_ffmpeg

@patch("subprocess.run")
def test_check_ffmpeg_success(mock_run):
    mock_run.return_value = MagicMock()
    # Should not raise an exception
    check_ffmpeg()

@patch("subprocess.run")
def test_check_ffmpeg_fail(mock_run):
    mock_run.side_effect = FileNotFoundError()
    
    with pytest.raises(SystemExit) as excinfo:
        check_ffmpeg()
    
    assert excinfo.value.code == 1
