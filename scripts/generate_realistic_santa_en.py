import os
import shutil
import subprocess
import imageio_ffmpeg

FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()

EN_FILES = [
    "santa_turn1_opening.mp3",
    "santa_turn2_gift_ask.mp3",
    "santa_turn3_cookies_ask.mp3",
    "santa_turn4_farewell.mp3",
    "santa_scenario_birthday.mp3",
    "santa_scenario_discipline.mp3",
    "santa_scenario_eve.mp3",
    "santa_intro_en.mp3",
    "santa_laugh_en.mp3",
]


def master_santa_voice(in_path: str, out_path: str) -> None:
    # Subtle natural pitch warmth + grandfatherly chest resonance + smooth loudness
    af = (
        "aresample=44100,"
        "asetrate=44100*0.94,aresample=44100,atempo=1.045,"
        "equalizer=f=110:width_type=o:width=1.5:g=4.5,"
        "equalizer=f=230:width_type=o:width=1.5:g=2.0,"
        "equalizer=f=3500:width_type=o:width=1.5:g=-1.5,"
        "acompressor=threshold=-18dB:ratio=2.5:attack=15:release=150,"
        "loudnorm=I=-16:TP=-1.5:LRA=11"
    )
    cmd = [
        FFMPEG,
        "-y",
        "-i",
        in_path,
        "-af",
        af,
        "-ar",
        "44100",
        "-ac",
        "1",
        "-b:a",
        "128k",
        out_path,
    ]
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


def main() -> None:
    backup_dir = "scratch/orig_en_audio"
    os.makedirs(backup_dir, exist_ok=True)
    android_dir = "android/app/src/main/assets/public/audio"
    ios_dir = "ios/App/App/public/audio"

    for filename in EN_FILES:
        src_public = os.path.join("public/audio", filename)
        if not os.path.exists(src_public):
            print(f"Skipping missing: {filename}")
            continue

        backup_path = os.path.join(backup_dir, filename)
        if not os.path.exists(backup_path):
            shutil.copy2(src_public, backup_path)

        master_santa_voice(backup_path, src_public)
        shutil.copy2(src_public, os.path.join(android_dir, filename))
        shutil.copy2(src_public, os.path.join(ios_dir, filename))
        print(f"Mastered & synced: {filename} ({os.path.getsize(src_public)} bytes)", flush=True)

    print("All English Santa audio files optimized and synced!", flush=True)


if __name__ == "__main__":
    main()
