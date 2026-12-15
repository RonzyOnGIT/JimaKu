# this file will be the orchestrator
from downloader import download_video


# for now download two things, one just audio, and another with audio and video since just audio is best for whisper
def generate_yt_subs(url: str):
    [video_file, audio_file, video_file_no_audio] = download_video("https://www.youtube.com/watch?v=1sJwzASH5ks")
    # transcription = transcribe(audio)
    # subs = transform_to_srt(transcription)
    # return subs
    return None
