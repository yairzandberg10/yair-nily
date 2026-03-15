from moviepy import VideoFileClip

video_path = r"C:\Users\yairz\Videos\מומר\כל מיני\בכפר של אחמד הבן דוד.mp4"
clip = VideoFileClip(video_path)
clip.preview() # זה יפתח חלון עם וידאו וסאונד
