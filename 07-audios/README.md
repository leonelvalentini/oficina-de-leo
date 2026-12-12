# Audio to text on your computer
You need Python 3.10 or newer. Save `transcribe.py` and your audio in the same folder and open the terminal **in that folder**.

**Linux and Mac** (tested on Linux; on Debian or Ubuntu you may need `sudo apt install python3-venv`):
```
python3 -m venv voice
voice/bin/pip install faster-whisper "av==16.*"
voice/bin/python transcribe.py audio.ogg
```
**Windows** (same steps, not tested by us yet):
```
py -m venv voice
voice\Scripts\pip install faster-whisper "av==16.*"
voice\Scripts\python transcribe.py audio.ogg
```
The first run downloads the model (about 1.5 GB). For a lighter one, add `small` at the end.
