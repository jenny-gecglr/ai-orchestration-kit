# Worked example: the author's production process

This is the author's own process for one long media production job, shown as one example of the method. You do not need any interest in video to use the playbook; read this page to see every guide working together on one long, real job.

[Back to the README](../README.md)

## The job in one picture

```mermaid
%%{init: {"theme":"base","themeVariables":{"fontFamily":"Georgia, serif","primaryColor":"#1F3026","primaryTextColor":"#C7B3A3","primaryBorderColor":"#8F8E66","lineColor":"#8F8E66","tertiaryTextColor":"#C7B3A3","edgeLabelBackground":"#1F3026"}}}%%
flowchart TD
    R["Study a reference video<br/>Gemini watches, ffmpeg measures"] --> I["Idea card"]
    I --> H["Hook"]
    H --> S["Script"]
    S --> C{"Python: script rules<br/>originality check"}
    C --> D["Description"]
    D --> V["Voice-over with<br/>word timestamps"]
    V --> P["Image prompts"]
    P --> G["Images, small trial first"]
    G --> U["4K upscaling on Colab"]
    U --> E["Edit, section by section<br/>phone-size previews"]
    E --> F{"You say final render"}
    F --> X["Render"]
    X --> K["Publish package and cover"]
    K --> Y{"You publish"}
    Y --> Z["Post-publish review"]
    classDef cBase fill:#1F3026,stroke:#8F8E66,color:#C7B3A3,stroke-width:1.5px
    classDef cAsk fill:#582377,stroke:#A3787B,color:#E6D9CC,stroke-width:1.5px
    classDef cGate fill:#A3787B,stroke:#C7B3A3,color:#1D0C15,stroke-width:1.5px
    classDef cTool fill:#8F8E66,stroke:#C7B3A3,color:#1D0C15,stroke-width:1.5px
    classDef cOut fill:#77732C,stroke:#C7B3A3,color:#F2E8DD,stroke-width:1.5px
    class R,I,H,S,D,P,E,K cBase
    class C cGate
    class F,Y cAsk
    class V,G,U,X cTool
    class Z cOut
```

## Stages, gates and the guide behind each

| # | Stage | Who does it | Gate | Verified by | Principle (guide) |
|---|---|---|---|---|---|
| 0 | Study a reference video | Gemini watches local pieces; small Claude model samples frames; ffmpeg measures audio | The report agrees with frames and audio measurements | Python and ffmpeg, then a mid-size model | [03 Verification](../guides/03-verification.md), [06 Parallel work](../guides/06-parallel-work-and-its-limits.md) |
| 1 | Idea card | Claude | The author approves the title, cover text and promise | Author | [05 Gates](../guides/05-gates-and-human-approval.md) |
| 2 | Hook | Claude | The author says the hook is approved; the approved hook is copied into the script word for word | Author | [03 Verification](../guides/03-verification.md) |
| 3 | Script | Claude; the large model only for final creative writing, and only after approval (the kit's rule is to ask every time; here the author chose to give one standing approval for script writing) | Length, word counts, repetition rules pass | Python | [04 Model per stage](../guides/04-choosing-the-model-per-stage-and-controlling-cost.md) |
| 4 | Check | Python, then a mid-size model for what Python cannot measure (a separate large session if the large model wrote the script) | All measurable rules PASS, at most 2 rounds | Python | [03 Verification](../guides/03-verification.md) |
| 5 | Originality check | Python and the same checker as in stage 4 | No sentence copied or translated from the reference | Python | [03 Verification](../guides/03-verification.md) |
| 6 | Description | Claude | The first line is the title and the section timeline is present | Python | [02 Brief](../guides/02-delegating-with-a-brief.md) |
| 7 | Voice-over | A text to speech (TTS) service | Word-level timestamps saved; price shown before spending | Python; author approves the spend | [05 Gates](../guides/05-gates-and-human-approval.md) |
| 8 | Image prompts | Claude | One numbered, time-labelled list; the total of the times equals the audio duration | Python | [03 Verification](../guides/03-verification.md) |
| 9 | Images | Image tools, small trial first | Author approves the trial | Author, then Python | [05 Gates](../guides/05-gates-and-human-approval.md) |
| 10 | 4K upscaling | Google Colab GPU (Real-ESRGAN x4) | Every image has a 4K result | Python | [06 Parallel work](../guides/06-parallel-work-and-its-limits.md) |
| 11 | Edit | Python and ffmpeg, section by section | Each section previewed small; total duration equals audio duration | Python, then author | [05 Gates](../guides/05-gates-and-human-approval.md) |
| 12 | Render | ffmpeg | Starts only when the author says "final render" | Author | [05 Gates](../guides/05-gates-and-human-approval.md) |
| 13 | Publish package and cover | Claude writes; ChatGPT in Chrome draws the cover | Cover measurements and the hand test pass | Python, then author | [03 Verification](../guides/03-verification.md) |
| 14 | Post-publish review | Manager | Notes and decisions written down | Python memory check | [07 Memory](../guides/07-memory-and-handing-over-to-a-new-conversation.md) |

Throughout: every decision made on the author's behalf goes into the decisions file with its reason, and around 25 percent context the job moves to a new conversation through a checked handoff note ([Guide 07](../guides/07-memory-and-handing-over-to-a-new-conversation.md)).

## Stage 0 in detail: Gemini watches a local video

Gemini through `agy` can watch a **local** video file. It cannot watch a link to an online video, so a local copy is needed. The author downloads a low resolution (480p) copy; check that you are allowed to download and use the video, because platforms restrict automated downloading.

1. **Get a low resolution local copy.**

   ```bash
   yt-dlp -f "bv*[height<=480]+ba/b[height<=480]" --merge-output-format mp4 -o reference.mp4 "<link you are allowed to download>"
   ```

2. **Cut it into pieces of about 4 minutes 20 seconds** (260 seconds). A single 21-minute piece timed out; pieces of this length finished, each taking about 3 to 10 minutes.

   ```bash
   mkdir pieces
   ffmpeg -i reference.mp4 -c copy -f segment -segment_time 260 -reset_timestamps 1 pieces/piece%03d.mp4
   ```

3. **Send each piece to Gemini**, at most two at a time, 20 to 30 seconds apart, each with its own output file:

   ```bash
   agy -p "Watch piece000.mp4. Make a minute by minute table: time, what is on screen, what is said." --add-dir pieces --print-timeout 600s > watch-piece000.md
   ```

   Starting seven jobs at once caused a sign-in race and empty results, which is why the limit is two.
4. **Measure instead of trusting.** A small Claude model pulls sample frames and compares them with the table rows; ffmpeg measures the audio:

   ```bash
   mkdir frames
   ffmpeg -i reference.mp4 -vf fps=1/30 frames/f%04d.jpg
   ffmpeg -i reference.mp4 -af volumedetect -f null -
   ffmpeg -i reference.mp4 -af silencedetect=noise=-40dB:d=1 -f null -
   ```

   A video analysis tool once claimed the reference had music and effects; the measurement showed it had none. A single tool's claim is never used alone.
5. **Final audit** by a mid-size Claude model, comparing the merged timeline with the frames and measurements.
6. **Learn structure, not sentences.** What is kept from a reference is its structure and formula: how it opens, how often the picture changes, where the turns come. No sentence is copied or translated.

## Transcripts

Transcripts of reference videos come from Gemini and NotebookLM. Paid, credit-based tools are never spent on transcripts. The NotebookLM MCP tools `notebook_list`, `notebook_get` and `notebook_query` are what the author uses; sign-in happens in a separate Chrome profile because Chrome 136 and later blocked it in the main profile, and the password and phone approval stay with the author. The MCP timeouts were raised to 120000 ms. See [Guide 08](../guides/08-reading-and-research-pipeline.md) and [youtube-to-second-brain](https://github.com/jenny-gecglr/youtube-to-second-brain).

## The script stages: instructions and checker in step

The rules for each kind of text live in a master prompt (a long instruction file reused every time) and in a Python checker. The two must match one to one: when a rule changes, both change in the same job and the checker's self-test runs. Python checks every measurable rule: length, word counts, repetition, prompt counts, and later that the total duration equals the audio duration. [check-ai-writing-kit](https://github.com/jenny-gecglr/check-ai-writing-kit) is the general version of this idea.

## Voice-over

The voice-over is generated with a TTS service, and word-level timestamps (the start and end time of every spoken word) are saved, so captions and scene cuts can follow the words. The price is shown and approved before anything is spent. See [voiceover-with-word-timing](https://github.com/jenny-gecglr/voiceover-with-word-timing).

## Images and 4K

Images are made after a small trial is approved. They are then upscaled to 4K in a Google Colab GPU session with Real-ESRGAN x4, through a Drive folder hand-off: the images go into a Drive folder, the Colab session writes the 4K results back to Drive, and the 4K files are never stored on the local disk. See [batch-upscale-to-4k-use-google-colab-gpu](https://github.com/jenny-gecglr/batch-upscale-to-4k-use-google-colab-gpu). How the author builds a set of images that must match a real object is shown in the [3D object set example](3d-object-set-worked-example.md).

Each scene that needs animation gets one code-based tool, chosen from a short decision table: Python and ffmpeg by default, Manim for formulas, PixiJS for particles, Rapier for falling objects, Three.js for a 3D orbit. Frames are drawn as a pure function of time, so every frame can be made again exactly, and there is a preview before any render. See [pick-the-right-animation-tool](https://github.com/jenny-gecglr/pick-the-right-animation-tool).

## Edit and render

1. The edit is built **section by section**, not all at once.
2. Each section is shown as the **smallest phone-size preview**, for example:

   ```bash
   ffmpeg -i section03.mp4 -vf scale=-2:360 -c:v libx264 -crf 32 -c:a aac -b:a 64k preview03.mp4
   ```

3. A fix touches only the section it belongs to.
4. Python checks that the total duration equals the audio duration.
5. The full render starts **only when the author says "final render"**.
6. Intermediate files are deleted only after upload, and only with permission.

## The cover image

1. Claude writes the image brief from a **measured** report on reference covers, not from impressions.
2. ChatGPT in Chrome draws it (Work tab, top model, "High" level), with reference images attached every time: character, style poster, expression.
3. One ChatGPT conversation per video; a new conversation only after a problem in the current one.
4. Files are uploaded by finding the hidden file input in the page and passing the file path with the browser tool.
5. Before a prompt is pasted through the clipboard, the clipboard is read back and checked, because another session may share it.
6. Python measures the result: text size and position, the share of the picture taken by the figure, brightness and colour tone against the reference image, and readability at a small size (168x94 pixels). Colour and brightness are measured against the reference image, not guessed.
7. **Hand test:** with the title hidden, the cover must still explain the topic.
8. When Gemini generates an image, the author checks every run that the label "Creating your image with Nano Banana 3" appears, to be sure of the model.

A small sketch of the 168x94 readability step, using the Pillow library:

```python
from PIL import Image
import sys
img = Image.open(sys.argv[1]).convert("RGB")
img.resize((168, 94), Image.LANCZOS).save("cover-small.png")
print("saved cover-small.png: look at it at 100 percent zoom")
```

## Memory and handoff on this job

Decisions, rules and lessons live in plain markdown notes that every session reads first. Before closing, the session writes new decisions there, and a Python check reports what is missing. A long production job usually crosses more than one conversation; each crossing uses the checked handoff note from [Guide 07](../guides/07-memory-and-handing-over-to-a-new-conversation.md).

## What stays with the author

- Approving the idea, the trial image and each section preview
- Saying "final render"
- Spending credits or money (voice-over, image tools)
- Publishing
- Deleting intermediate files
- Using the large Claude model

## Use it for other work

*Idea, not something the author has done.* Swap the video stages for any long job with many outputs: a report with charts, a course with lessons, a product catalogue. Keep the skeleton: a reference studied by cheap readers and measured, a draft held to rules by a matching checker, one trial before a batch, section by section review, a final step that only you can start.
