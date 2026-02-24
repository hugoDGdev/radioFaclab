import os
import random
import subprocess

#To use this program, please create a "icecast.txt" file in the same dir with your icecast
#password on the first line, your hostname on the second and the port on the third. Nothing else needed

icecast = open("icecast.txt", "r")
icecastL = []

for line in icecast:
   icecastL.append(line.strip()) 
icecast.close()

print(icecastL)

icecast_url = "icecast://source:" + icecastL[0] + "@" + icecastL[1] + ":" + icecastL[2] + "/stream"
path = "../music/test"

songs = os.listdir(path)
print(songs)
random.shuffle(songs)
print(songs)

song = path + "/" + songs[random.randint(0, len(songs)-1)]

command = [
    "ffmpeg",
    "-re",                # lecture en temps réel pour le streaming
    "-i", song,           # fichier d'entrée
    "-vn",
    "-c:a", "libmp3lame", # ré-encodage en mp3
    "-b:a", "192k",       # <-- virgule ajoutée ici !
    "-f", "mp3",          # format de sortie mp3
    "-loglevel", "warning",
    icecast_url           # URL du serveur Icecast
]

process = subprocess.Popen(command)

try:
    process.wait()
except KeyboardInterrupt:
    process.terminate()
    print("Streaming arrêté.")