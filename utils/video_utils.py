import ffmpeg, os

def extract_audio(video_path, audio_path):
    ffmpeg.input(video_path).output(audio_path, **{'q:a': 0, 'map': 'a'}).run(overwrite_output=True)

def combine_audio(video_path, audio_path):
    out_path = video_path.replace(".mp4", "_with_audio.mp4")
    ffmpeg.input(video_path).output(out_path, i=audio_path, vcodec='copy', acodec='aac', strict='experimental').run(overwrite_output=True)
    return out_path

def trim_video(video_path, start, duration):
    out_path = video_path.replace(".mp4", "_trimmed.mp4")
    ffmpeg.input(video_path, ss=start, t=duration).output(out_path).run(overwrite_output=True)
    return out_path
