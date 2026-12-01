"""Write a phone's 1%-battery last words to /output/entry.txt and stdout.

Because the grading harness mounts this repository read-only at /bot, the output
is staged in a temporary file under /tmp before copying to /output/entry.txt
(with a direct-write fallback if staging or copying fails).
"""

import os
import shutil
import tempfile

# Hard-coded last words spoken by the phone as its battery hits 1%.
LAST_WORDS = (
    "I'm at 1% after 11 hours of screen time today, so don't try to save me—"
    "Low Power Mode was hospice, your 68 open tabs were terminal, and this is a mercy killing."
)


def main() -> None:
    # Stage the output under /tmp first since the repo is mounted read-only at /bot,
    # then copy to /output/entry.txt with a direct-write fallback if staging fails.
    output_dir = "/output"
    output_path = os.path.join(output_dir, "entry.txt")
    payload = LAST_WORDS + "\n"

    tmp_path = None
    copied = False

    try:
        fd, tmp_path = tempfile.mkstemp(prefix="entry_", suffix=".txt", dir="/tmp")
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            f.write(payload)
    except OSError:
        tmp_path = None

    if tmp_path is not None:
        try:
            os.makedirs(output_dir, exist_ok=True)
            shutil.copyfile(tmp_path, output_path)
            copied = True
        except OSError:
            copied = False
        finally:
            try:
                os.remove(tmp_path)
            except OSError:
                pass

    if not copied:
        try:
            os.makedirs(output_dir, exist_ok=True)
        except OSError:
            pass
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(payload)

    print(LAST_WORDS)


if __name__ == "__main__":
    main()
