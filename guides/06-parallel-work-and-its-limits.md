# 06. Parallel work and its limits

**What you learn:** how to run sub-agents side by side without them getting in each other's way, how to cut big inputs into pieces, and what to do when a job goes quiet.

[Back to the README](../README.md) · Previous: [05. Gates and human approval](05-gates-and-human-approval.md) · Next: [07. Memory and handing over](07-memory-and-handing-over-to-a-new-conversation.md)

## The principle

Running agents in parallel saves waiting time, but only up to a point. Past that point, jobs start to collide: at sign-in, on shared files, on a shared clipboard. The author's limits:

| Limit | Value |
|---|---|
| Parallel jobs on the same agent | At most 2 |
| Gap between starts | 20 to 30 seconds |
| Output files | One unique file name per job |
| Big inputs | Cut into pieces before sending |
| Timeout for a reading job | `--print-timeout 600s` for long pieces; at least 300 seconds for image work |
| A job with no output | After 3 minutes, start the same job on another agent |

## How it works

1. **Split the input.** Decide what one piece is: a group of files, a chapter, a range of rows, or a time range of a long media file. Smaller pieces fail less often and lose less when they do.
2. **Name every output uniquely.** Include the piece and the agent: `out-piece03-gemini.md`. Two jobs that write to the same file overwrite each other.
3. **Start two jobs, staggered.** In a bash shell:

   ```bash
   agy -p "$(cat brief-piece01.txt)" --add-dir ./piece01 --print-timeout 600s > out-piece01-gemini.md &
   sleep 25
   agy -p "$(cat brief-piece02.txt)" --add-dir ./piece02 --print-timeout 600s > out-piece02-gemini.md &
   wait
   ```

   In PowerShell:

   ```powershell
   $a = Start-Job { Set-Location $using:PWD; agy -p (Get-Content brief-piece01.txt -Raw) --add-dir ./piece01 --print-timeout 600s | Out-File -Encoding utf8 out-piece01-gemini.md }
   Start-Sleep -Seconds 25
   $b = Start-Job { Set-Location $using:PWD; agy -p (Get-Content brief-piece02.txt -Raw) --add-dir ./piece02 --print-timeout 600s | Out-File -Encoding utf8 out-piece02-gemini.md }
   Wait-Job $a, $b
   ```

   When one finishes, start the next piece. Never more than two on the same agent.
4. **Keep the other pieces in a queue.** A third reading job waits until one of the two is finished. It is not started as a third Gemini job, and it is not sent to ChatGPT.
5. **Watch for silence.** For ordinary jobs, if a job has written nothing after 3 minutes, start the same brief on another agent. Keep whichever result arrives first and passes the checks.
6. **Check every output.** Python confirms that every piece has an output file, that none is empty, and that the expected shape is there (for example, a table with at least N rows).
7. **Run only the missing pieces again.** Do not rerun the whole batch because one piece came back empty.
8. **Give unattended jobs a limited retry.** A long job that runs while you are away is started through a small wrapper that runs the same command again after an error, skips the pieces that are already finished, and stops after a fixed number of tries. A promise to report back is not enough: one of the author's overnight jobs stopped on a single error and nobody noticed until midday.

## Cutting big inputs

For text, a short Python script that cuts at paragraph ends:

```python
import sys
text = open(sys.argv[1], encoding="utf-8").read()
limit = int(sys.argv[2]) if len(sys.argv) > 2 else 8000   # characters per piece
pieces, current = [], ""
for para in text.split("\n\n"):
    if current and len(current) + len(para) > limit:
        pieces.append(current)
        current = ""
    current += para + "\n\n"
if current.strip():
    pieces.append(current)
for i, p in enumerate(pieces, 1):
    open(f"piece{i:02d}.txt", "w", encoding="utf-8").write(p)
print(f"{len(pieces)} pieces")
```

For a long audio or video file, ffmpeg cuts it into pieces of a fixed length without re-encoding (260 seconds is about 4 minutes 20 seconds):

```bash
ffmpeg -i input.mp4 -c copy -f segment -segment_time 260 -reset_timestamps 1 piece%03d.mp4
```

Times inside each piece then start at zero; add the piece's start time back when you merge the results. Cutting without re-encoding (`-c copy`) happens at keyframes, so the pieces are not exactly the same length: read each piece's real duration with `ffprobe` before you add times.

## Checks

| Check | How | Pass when |
|---|---|---|
| Every piece has an output | Python lists expected and actual output files | No missing file |
| No empty output | Python checks file sizes | Every file above a small minimum |
| Expected shape present | Python counts table rows or list items | At least the minimum per piece |
| No overwrite | Python checks that output names are unique | No duplicates |
| No more than 2 jobs at once | Read the start log | Never 3 overlapping jobs on one agent |

A minimal completeness check:

```python
import pathlib, sys
expected = int(sys.argv[2])
files = sorted(pathlib.Path(sys.argv[1]).glob("out-piece*.md"))
empty = [f.name for f in files if f.stat().st_size < 200]
print(f"expected {expected}, found {len(files)}, empty {len(empty)}")
print("PASS" if len(files) == expected and not empty else "FAIL", *empty)
```

## What we do now and why

| Situation | What to do | Why |
|---|---|---|
| Many jobs for the same agent | At most 2 at a time, started 20 to 30 seconds apart | Seven jobs started together raced at sign-in and came back empty |
| Every job writes a result file | Give each a unique name | Shared names overwrite each other |
| One very large input | Cut it into pieces | One 21-minute piece timed out; pieces of about 4 minutes 20 seconds finished, each in about 3 to 10 minutes |
| Image reading jobs | Use a print timeout of at least 300 seconds | Image work needs more time than a short default allows |
| A job is silent | After 3 minutes, start it on another agent | Waiting on a silent job blocks the line |
| Several sessions share one computer | Read the clipboard back before pasting from it | Another session can overwrite a shared clipboard |
| One piece came back empty | Rerun only that piece | The rest are already good |

## Illustrative example: reading 40 policy documents

*Illustrative example, not a record of a real run.*

1. Python groups the 40 documents into 8 folders of 5.
2. Gemini reads folders 1 and 2, started 25 seconds apart. Folders 3 to 8 wait in the queue.
3. As each job finishes, the next folder starts, never more than two on Gemini.
4. Folder 6 is silent after 3 minutes, so the same brief goes to the small Claude model; its answer arrives first and is kept.
5. Python confirms 8 output files, none empty, each with at least one finding per document.
6. The small Claude model merges the 8 files; the manager checks a sample of findings against the documents.

## Evidence from the author's work

The author learned these limits on long reading jobs with Gemini through `agy`: starting 7 jobs at once caused a sign-in race and empty results, and a single 21-minute piece timed out while pieces of about 4 minutes 20 seconds finished.

## Prompts you can copy

- "Cut this input into pieces and run them on Gemini, at most two at a time, 25 seconds apart, each with its own output file."
- "If any job is silent for 3 minutes, start the same brief on the smallest Claude model and keep the first answer that passes."
- "Check that every piece has a non-empty output and rerun only the missing ones."
- "Before you paste anything from the clipboard, read it back and compare it with what you expect."

## Checklist

- [ ] At most 2 parallel jobs per agent, staggered
- [ ] Unique output file per job
- [ ] Big inputs cut into pieces
- [ ] Timeouts set for long and image jobs
- [ ] 3 minute fallback to another agent
- [ ] Only missing pieces rerun
