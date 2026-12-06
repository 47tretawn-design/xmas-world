"""Make a voiced video: ElevenLabs voice (key in /srv/etsylister/elevenlabs_key.txt) + music bed + video.
usage: voiceover.py <video_url> <script_txt_path> <music_url> <out.mp4>
"""
import sys, json, subprocess, urllib.request
VOICE = 'gh4IalKteKlrMHVyXnOg'
key = open('/srv/etsylister/elevenlabs_key.txt').read().strip()
video_url, script_path, music_url, out = sys.argv[1:5]
text = open(script_path).read().strip()
FF = subprocess.run(['bash', '-lc', 'command -v ffmpeg || ls /usr/local/bin/ffmpeg'], capture_output=True, text=True).stdout.split()[0]


def dl(u, p):
    urllib.request.urlretrieve(u, p); return p


req = urllib.request.Request(f'https://api.elevenlabs.io/v1/text-to-speech/{VOICE}?output_format=mp3_44100_128',
                             data=json.dumps({'text': text, 'model_id': 'eleven_multilingual_v2',
                                              'voice_settings': {'stability': 0.5, 'similarity_boost': 0.85, 'style': 0.25}}).encode(),
                             headers={'xi-api-key': key, 'Content-Type': 'application/json'})
open('/tmp/vo.mp3', 'wb').write(urllib.request.urlopen(req).read())
dl(video_url, '/tmp/vo_in.mp4'); dl(music_url, '/tmp/vo_music.mp3')
dur = lambda p: float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p], capture_output=True, text=True).stdout)
vd, ad = dur('/tmp/vo_in.mp4'), dur('/tmp/vo.mp3')
total = max(vd, ad + 1.0)
# loop video if the voice is longer; voice starts at 0.4 s; music ducked under voice, fades out at end
subprocess.run([FF, '-v', 'error', '-y', '-stream_loop', '-1', '-i', '/tmp/vo_in.mp4', '-i', '/tmp/vo.mp3', '-i', '/tmp/vo_music.mp3',
                '-filter_complex',
                f'[1:a]adelay=400|400,volume=1.0[v];[2:a]volume=0.13,afade=t=out:st={total-1.5:.2f}:d=1.5[m];[v][m]amix=inputs=2:duration=longest:normalize=0,atrim=0:{total:.2f}[a]',
                '-map', '0:v', '-map', '[a]', '-t', f'{total:.2f}', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '21', '-pix_fmt', 'yuv420p',
                '-c:a', 'aac', '-b:a', '160k', '-movflags', '+faststart', out], check=True)
print(json.dumps({'video_s': vd, 'voice_s': ad, 'out_s': total, 'out': out}))
