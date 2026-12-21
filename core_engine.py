
import os
import re
import json
# from mutagen.easyid3 import EasyID3
# from mutagen.mp3 import MP3
# import librosa

# -----------------------------------------
# GENRE PRIORITY MAPPING
# -----------------------------------------
GENRE_KEYWORDS = [
    ("PRO ELECTRO", ["PROGRESSIVE ELECTRO", "PRO ELECTRO"]),
    ("ELECTRO", ["ELECTRO"]),
    ("CLUB", ["CLUB"]),
    ("MASHUP", ["MASHUP"]),
    ("PVT EDIT", ["PVT EDIT", "PVT", "EDIT"]),
    ("BOOTLEG", ["BOOTLEG"])
]
