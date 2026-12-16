# makes calls to whisper's API 
# for now gonna use turbo model, seems farily accurate with decent speed and my gpu has enough vram to do it
import whisper
from whisper.utils import get_writer

def transcribe_audio_file(model: whisper.Whisper, audio_file: str):
    try:
        res = model.transcribe(audio_file, language="ja")
        subtitle_obj = get_writer("srt", ".")
        subtitle_obj(res, audio_file)
    except Exception as e:
        traceback.print_exc()
        print(f"error transcribing: {str(e)}")

