# Reverse engineering a video

Seven steps, from the owner's reference prompt of 9 December 2026:
download, measure every cut and shot, words / wpm / loudness / top six
colours, read the contact sheet, tag SEEN / INFERRED / UNKNOWN, save it
all in `style.json`, rebuild the style on our own topic.

`measure.py` does steps 2, 3 and the sheets for 4. Steps 4 to 7 are
judgement, done by a session reading the sheets.

    python3 -I _tools/video/measure.py VIDEO OUTDIR --subs CAPTIONS.vtt

It writes `OUTDIR/measured.json` and `OUTDIR/sheet-NN.jpg`, 24 shots to a
sheet, each labelled with its number, start and length.

## What it measures

- **Cuts.** ffmpeg's scene score, threshold 0.3. Two cuts closer than
  0.2 s count as one, so a flash is not two shots. A slow dissolve can
  fall under the threshold and read as no cut; lower `--threshold` to
  0.2 and compare if the sheet shows two shots in one tile.
- **Shots.** Count, cuts per minute, mean, median, shortest, longest,
  how many are under 1 s and over 5 s, and the mean in each quarter of
  the running time, which is the pacing curve.
- **Loudness.** EBU R128: integrated LUFS, loudness range, true peak,
  and the 10th and 90th percentile of short-term loudness.
- **Colours.** k-means in RGB over one frame a second at 160px, six
  clusters, fixed seed so a rerun gives the same answer. Each with its
  share of the picture and its luma. Plus mean luma and saturation.
- **Words.** From a `.vtt` or `.srt`. YouTube's auto-captions repeat each
  line as it rolls, so a line equal to the one before it is counted
  once. wpm is given over speech time and over the whole running time.

**Everything in `measured.json` is SEEN**: read off the file. Nothing in
it is a judgement, which is what keeps step 5 honest.

## Verified, 9 December 2026

On a built video with known answers: five shots of 2, 0.5, 3, 1.5 and
4 s in the brand's three colours, a tone, three captions.

- Cuts at 2.00, 2.52, 5.52 and 7.04 s, each on its exact frame. The
  offsets from 2.5, 5.5 and 7.0 are in the test file, because 0.5 s at
  25 fps rounds to 13 frames.
- Colours back as `#C7312A`, `#0F2B25` and `#ECE7DE` for `#C7392F`,
  `#102F27` and `#EFEAE1`: H.264's colour rounding, nothing more.
- 10 words, 7.5 s of speech, 80 wpm, the repeated caption counted once.
- Loudness −21.8 LUFS. **True peak read −13.0 dBTP on the AAC file
  against −18.1 on the raw tone**: the encoder's start-up click is real
  in the file, so the figure is right and it describes the encode, not
  the mix.

## Getting the video in

**YouTube refuses this cloud container, checked 15 December 2026.** The
network is unrestricted and the proxy passed the request; YouTube's own
player API answered 403, with Deno installed as yt-dlp now asks and
without it. That is YouTube blocking datacenter addresses, and a session
does not try to get round it. So a link alone does not work here.

What does:

1. **Download on the owner's own computer**, where YouTube answers a home
   connection, and put the files in Drive:

       brew install yt-dlp ffmpeg
       yt-dlp -f "bv*[height<=720][ext=mp4]+ba[ext=m4a]/b[ext=mp4]/b" \
         --merge-output-format mp4 \
         --write-subs --write-auto-subs --sub-langs "en.*,pt.*" \
         --sub-format vtt -o "%(id)s.%(ext)s" "<link>"

   720p is enough for cuts and colours and keeps the file small, which
   matters because the Drive connector hands a file over inside the
   conversation rather than as a file on disk. The `.vtt` beside it is
   step 3's words; without it there are no words, since no speech-to-text
   model is installed here.
2. **Run the session on that computer** through Remote Control, so yt-dlp
   and this script run there directly.

## What stays out of the repository

**The video, always.** The repository is public and the video is somebody
else's work. `style.json` and the contact sheets go in an underscore
folder, `_references/<slug>/`, which keeps them off the website and, like
every underscore file, does not keep them off GitHub.

Run Python on a downloaded file with `-I`, from outside the folder the
file is in.
