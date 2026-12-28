# Smart Audio Transcriber: Audio to Text, Honest Limits

A small Python sketch: check FFmpeg, load audio with pydub, cut ten-minute MP3 chunks into a temp folder, transcribe each chunk with a hosted speech model, join the text, ask a language model for punctuation, paragraphs and a three-bullet summary, then save Markdown and raw text beside the recording. Temp chunks are deleted in a finally block. Read the limits before trusting it with a real interview.

Write-up with honest limits: https://muhammadrauf.com/smart-audio-transcriber-audio-to-text-python/

## Honest scope

- Credit: FFmpeg preflight with install hints, ten-minute 64k MP3 chunks, temp cleanup in a finally block, raw transcript saved beside the formatted one, formatting failure falls back to raw text verified, low temperature 0.2, missing API key exits with failure verified.
- The documented package run command cannot start it, verified: there is no main module in the package. Use the module command below. Extra arguments are silently ignored.
- No speaker labels, no timestamps, no subtitle export, verified by reading every module, despite the product plan promising all three. The speech call requests plain text only, so timed segment evidence is never collected.
- The max_size_mb argument is accepted and ignored, verified: a one-megabyte limit produced identical chunks. Chunking is fixed ten minutes, exported bytes are never measured, mediainfo is imported and unused, whole audio is loaded into memory, cuts are mid-sentence with no overlap or silence detection.
- A failed middle chunk is silently skipped and the transcript joins around the hole, verified, with no gap marker, retry, per-chunk status, resume or failure exit. Only total emptiness exits with failure. Most other failures print and return success.
- Formatting can rewrite evidence: the whole transcript is sent in one unfenced prompt with no wording-preservation rule, reply unvalidated, 2,500 token truncation unchecked, summary status field never saved or checked.
- Not localized: audio chunks and the full transcript are uploaded to a third party with no warning, consent prompt, redaction, retention note or local model option. Temp chunks sit in the system temp folder during the run and survive a hard kill.
- Outputs overwrite existing transcripts silently beside the recording, with no provenance: no source, date, duration, model, language or chunk status in the Markdown.
- Empty audio produces zero chunks, verified. Decode failure exits the process from inside the chunker, verified. API key is checked only after chunking.
- Licence and README were empty.

## Installation

```bash
git clone https://github.com/muhammadrauf786/Smart-Audio-Transcriber.git
cd Smart-Audio-Transcriber
pip install -r requirements.txt
python -m src.main interview.mp3
```

Requires FFmpeg in PATH and an API key in the environment. Test on invented audio first, and never upload a sensitive recording without consent.

## Testing

Checked 28 December 2026. All four Python files compile. Stubbed execution verified chunk counts for five and twenty-five minutes, empty audio zero chunks, ignored size limit, decode failure exit, missing key exit, failed middle chunk silent join, and formatting fallback to raw text. Documented package command failure verified. Existing test suite not run, pytest, pydub, model library and dotenv not installed, committed tests only cover the FFmpeg check. No live speech or model call, no real recording touched.

## Build order

1. Fix run command and help, real argument parser, failure exit codes.
2. Check key, file type, duration and cost before chunking.
3. Make the size limit real, measure chunk bytes, silence-aware cuts with overlap, record chunk times.
4. Per-chunk status, retries, gap markers, resume without rebilling.
5. Timed segments, speaker labels or plain denial, subtitles only from real timing.
6. Wording-preserving formatting, reply validation, truncation checks, chunked long transcripts.
7. Upload warning, local model path, retention note, private temp permissions.
8. No silent overwrite, provenance in every output, broader tests.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Keep honest limits explicit in any change.

## License

MIT, see [LICENSE](LICENSE).
