# this file will be the orchestrator
from downloader import download_video
from transcription import transcribe_audio_file
import whisper

# for now download two things, one just audio, and another with audio and video since just audio is best for whisper
def generate_yt_subs(url: str):
    [video_file, audio_file, video_file_no_audio] = download_video(url)

    print(f"merged video file: {video_file}")
    print(f"audio file: {audio_file}")

    # load model instance
    model = whisper.load_model("turbo")

    transcribe_audio_file(model, audio_file)
    # subs = transform_to_srt(transcription)
    # return subs
    return None

generate_yt_subs("https://www.youtube.com/shorts/tgH_PfoAwf8")