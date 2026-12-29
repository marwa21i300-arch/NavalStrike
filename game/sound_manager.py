
import winsound
from pathlib import Path

SOUND_FOLDER = Path(__file__).resolve().parent.parent / "sounds"

SOUND_FILES = {
    "attack": "attack.wav",
    "miss": "miss.wav",
    "sunk": "ship_destroyed.wav",
    "victory": "victory.wav",
    "defeat": "defeat.wav"
}


def play_sound(sound_name):
    if sound_name not in SOUND_FILES:
        return

    sound_path = SOUND_FOLDER / SOUND_FILES[sound_name]

    if not sound_path.exists():
        print(f"Sound file not found: {sound_path}")
        return

    try:
        winsound.PlaySound(
            str(sound_path),
            winsound.SND_FILENAME | winsound.SND_ASYNC
        )
    except RuntimeError as error:
        print(f"Could not play sound: {error}")
