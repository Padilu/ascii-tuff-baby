import cv2
import numpy as np
import os
import sys
import time

def cari_video():
    video_files = []
    for file in os.listdir('.'):
        if file.lower().endswith(('.mp4', '.avi', '.mov', '.mkv', '.flv', '.wmv')):
            video_files.append(file)
    return video_files

def pilih_video():
    videos = cari_video()
    
    if not videos:
        print("Tidak ada video")
        print("Taruh video di folder yang sama")
        return None
    
    print("\nVideo ditemukan:")
    for i, video in enumerate(videos, 1):
        print(f"  {i}. {video}")
    
    while True:
        try:
            choice = input(f"\nPilih video (1-{len(videos)}): ")
            if choice.isdigit():
                idx = int(choice) - 1
                if 0 <= idx < len(videos):
                    return videos[idx]
            print(f"Masukkan 1-{len(videos)}")
        except KeyboardInterrupt:
            print("\nProgram dihentikan")
            return None

def frame_ke_ascii(frame, width=80):
    chars = "@%#*+=-:. "
    
    height = int(frame.shape[0] * width / frame.shape[1] / 2)
    resized = cv2.resize(frame, (width, height))
    gray = cv2.cvtColor(resized, cv2.COLOR_BGR2GRAY)
    normalized = gray / 255.0
    ascii_indices = (normalized * (len(chars) - 1)).astype(int)
    
    os.system('clear' if os.name == 'posix' else 'cls')
    
    print("\n" + "="*(width+2))
    for row in ascii_indices:
        line = "".join(chars[pixel] for pixel in row)
        print(f" {line}")
    print("="*(width+2))

def mainkan_video(video_path, width=80, skip_frames=2):
    cap = cv2.VideoCapture(video_path)
    
    if not cap.isOpened():
        print(f"Tidak bisa buka video: {video_path}")
        return
    
    fps = cap.get(cv2.CAP_PROP_FPS)
    frame_count = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    duration = frame_count / fps
    
    print(f"\nVideo: {os.path.basename(video_path)}")
    print(f"FPS: {fps}")
    print(f"Frame: {frame_count}")
    print(f"Durasi: {duration:.1f} detik")
    print(f"Lebar ASCII: {width} karakter")
    print(f"Skip frame: {skip_frames}")
    print("\nKontrol:")
    print("   SPACE = Pause/Play")
    print("   Q     = Keluar")
    print("   +     = Perbesar")
    print("   -     = Perkecil")
    print("\n" + "="*50)
    
    input("ENTER untuk mulai...")
    
    frame_num = 0
    paused = False
    current_width = width
    
    try:
        while True:
            if not paused:
                ret, frame = cap.read()
                if not ret:
                    print("\nVideo selesai!")
                    break
                
                for _ in range(skip_frames - 1):
                    cap.read()
                
                frame_ke_ascii(frame, current_width)
                
                print(f"\nFrame: {frame_num}/{frame_count} | FPS: {fps:.1f} | Lebar: {current_width}")
                print("SPACE = Pause | Q = Quit | +/- = Ukuran")
                
                frame_num += skip_frames
                
                time.sleep(1.0 / (fps / skip_frames))
            
            try:
                import select
                if sys.stdin in select.select([sys.stdin], [], [], 0.01)[0]:
                    key = sys.stdin.read(1).lower()
                    
                    if key == ' ':
                        paused = not paused
                        print("\nPAUSED" if paused else "\nPLAYING")
                    elif key == 'q':
                        print("\nKeluar...")
                        break
                    elif key == '+':
                        current_width = min(150, current_width + 10)
                        print(f"\nLebar: {current_width}")
                    elif key == '-':
                        current_width = max(40, current_width - 10)
                        print(f"\nLebar: {current_width}")
                        
            except:
                pass
                
    except KeyboardInterrupt:
        print("\nProgram dihentikan")
    finally:
        cap.release()
        cv2.destroyAllWindows()
        print("\nSelesai!")

def main():
    print("\n" + "="*50)
    print("VIDEO TO ASCII")
    print("="*50)
    
    video_path = pilih_video()
    if not video_path:
        return
    
    print("\nPilih mode:")
    print("1. Cepat (60 karakter, skip 3 frame)")
    print("2. Standard (80 karakter, skip 2 frame)")
    print("3. Detail (100 karakter, skip 1 frame)")
    
    config = {
        '1': (60, 3),
        '2': (80, 2),
        '3': (100, 1)
    }
    
    while True:
        choice = input("\nPilih (1-3): ").strip()
        if choice in config:
            width, skip = config[choice]
            break
        print("Pilih 1, 2, atau 3")
    
    mainkan_video(video_path, width, skip)

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nProgram dihentikan")
    except Exception as e:
        print(f"\nError: {e}")
        print("Install: pip install opencv-python")