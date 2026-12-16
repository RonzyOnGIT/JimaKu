# handles downloading youtube video and extracting audio
from yt_dlp import YoutubeDL
from pprint import pprint

# so what method does this file need
# this file will directly call ytdlp apis, then just call other methods to transcribe
# it will then return the subtitle file back to application so 

# downloads video and audio
# consider paths parameter to specify where to download the video to
vid_options = {
    "keepvideo": True,
    "format": "bestvideo+bestaudio",
    "outtmpl": "%(title).200B [%(id)s].%(ext)s"
}

'''
After looking at the output of extract info, important fields from requested_downloads field:

__files_to_merge: [], this array contains audio and video individuals
filename: this is the filename to return which is the merged file
filepath: path of merged file - probably use this one, since its absolute path (str)

this array contains audio and video tracks (two objects, each one being the video and audio tracks)
inside each object, will want the filepath
requested_formats: [
    {},
    {}
    'acodec': 'none' this tells u if its audio, if not none then its audio
]
'''

# returns (merged video file, audio track, video track no audio)
def download_video(url: str) -> tuple[str, str, str]:
    with YoutubeDL(params=vid_options) as ydl:
        # return_value = ydl.download([url])
        info = ydl.extract_info(url, download=True)
        # pprint(info["requested_downloads"])
        response_object = info["requested_downloads"][0]
        merged_video_file_path = response_object["filepath"]

        audio_track = ''
        video_track = ''
        for track in response_object["requested_formats"]:
            # the audio track will contain some string value for 'acodec'
            if track["acodec"] == 'none':
                video_track = track["filepath"]
                continue
            else:
                audio_track = track["filepath"]

        return (merged_video_file_path, audio_track, video_track)
    