import os
root = r'C:\Users\Jarvis\Documents\JarvisOS'
for dirpath, dirnames, filenames in os.walk(root):
    for f in filenames:
        if f.lower() == 'ffmpeg.exe':
            print(os.path.join(dirpath, f))
            raise SystemExit(0)
print('NOT FOUND')
