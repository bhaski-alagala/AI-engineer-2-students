"""Lab 7: COPY photos into folders. Needs a model that accepts images."""
import base64, pathlib, shutil
from tinyai import TinyAI

LABELS = ["family", "receipt", "nature", "other"]

def label(path, ai):
    kind = "png" if path.suffix.lower() == ".png" else "jpeg"
    data = base64.b64encode(path.read_bytes()).decode()
    reply = ai.chat([{"role": "user", "content": [
        {"type": "text", "text": "Reply with one word: " + ", ".join(LABELS)},
        {"type": "image_url", "image_url": {"url": f"data:image/{kind};base64,{data}"}}]}])
    word = reply.strip().lower().strip(".")
    return word if word in LABELS else "other"

if __name__ == "__main__":
    ai = TinyAI()
    for f in pathlib.Path("photos").iterdir():
        if f.suffix.lower() in (".jpg", ".jpeg", ".png"):
            target = pathlib.Path("sorted") / label(f, ai)
            target.mkdir(parents=True, exist_ok=True)
            shutil.copy2(f, target / f.name)
            print(f.name, "->", target)
