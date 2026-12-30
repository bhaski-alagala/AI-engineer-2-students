"""Lab 11: audio file -> text (on this computer) -> action list."""
import sys
from faster_whisper import WhisperModel
from tinyai import TinyAI

model = WhisperModel("base", device="cpu", compute_type="int8")
segments, _ = model.transcribe(sys.argv[1])
text = " ".join(s.text for s in segments)
print(text, "\n---")
print(TinyAI().ask("List decisions and actions with owners. Write 'unknown' if "
                   "not said. Transcript:\n" + text[:8000]))
