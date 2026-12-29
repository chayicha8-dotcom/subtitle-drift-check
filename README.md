# Subtitle Drift Check

Would one time shift fix your subtitles? Compare matching words near the start, middle and end before moving an entire track. This offline Python 3 command reads timestamps only. It never edits the subtitle file.

    python -m pip install subtitle-drift-check
    subtitle-drift-check delay.csv

Save this example as delay.csv or download both [example files](https://github.com/chayicha8-dotcom/subtitle-drift-check).

```csv
reference_ms,subtitle_ms
1120,1520
49560,49960
89620,90020

```

The reference times come from three exported cue starts in the [Reeltext subtitle timing example](https://getreeltranscript.com/instagram-transcript-subtitle-drift). Both subtitle columns are simulations. The delay example adds 400 ms to each start. The stretch example multiplies each start by 1.01. These are not observed transcription errors.

## Use your own measurements

1. Match the exact same edit and playback speed. Listen for a distinct word at each checkpoint.
2. Copy either CSV and enter its audio onset in reference_ms and corresponding subtitle start in subtitle_ms. Use nonnegative milliseconds in chronological order.
3. Read the suggested shift. Negative means move subtitles earlier. A positive residual means that cue would still appear late.
4. Check the largest residual by ear. If errors change abruptly, inspect cuts before rescaling. Keep an untouched copy.

The shift is the negative median of subtitle minus reference times. It minimizes the sum of absolute errors at the sampled points. The fixed example leaves zero error. The stretch example leaves the first point 484.4 ms early and the last 400.6 ms late. Three samples cannot identify the cause or guarantee alignment between them.
