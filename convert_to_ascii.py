import cv2
import sys
import shutil
import os
import time
import threading

# Open the video
def convert_video_to_ascii(video_path,  output_dir=None):
    term_width, term_height = shutil.get_terminal_size()
    char_aspect = 1
    width, height = term_width, int(term_height * char_aspect)

    if output_dir is not None:
        os.makedirs(output_dir, exist_ok=True)

    cap = cv2.VideoCapture(video_path)

    fps = cap.get(cv2.CAP_PROP_FPS)
    frame_delay = 1 / fps  # seconds per frame



    # Check if the video was opened successfully
    if not cap.isOpened():
        raise IOError("Cannot open video file")
    
    frame_index = 0
    while True:
        start_time = time.time()

        ret, frame = cap.read()

        if not ret:
            break

        frame = cv2.resize(frame, (width, height))

        grey = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

        ascii_chars = r"""$@B%8&WM#*oahkbdpqwmZO0QLCJUYXzcvunxrjft/\|()1{}[]?-_+~<>i!lI;:,"^`'. """
        ascii_chars = ascii_chars[::-1]  # Reverse for correct mapping

        ascii_image = ""
        for row in grey:
            for pixel in row:
                ascii_image += ascii_chars[pixel * len(ascii_chars) // 256]
            ascii_image += "\n"
        
        #cv2.imshow("Video", frame)

        if(output_dir is not None):
            frame_file = os.path.join(output_dir, f"frame{frame_index:03d}.txt")
            with open(frame_file, "w") as f:
                f.write(ascii_image)
            frame_index += 1
        else:
            print("\033[H\033[J", end="")   # move cursor to home + clear screen
            print(ascii_image, end="")

        # Press 'q' to quit early
        if cv2.waitKey(25) & 0xFF == ord('q'):
            break

        elapsed = time.time() - start_time
        time.sleep(max(frame_delay - elapsed, 0))

    # Release resources
    cap.release()
    cv2.destroyAllWindows()

def play_audio(video_path):
    os.system(f"ffplay -nodisp -autoexit -loglevel quiet \"{video_path}\"")


if __name__ == "__main__":
    try:
        video_path = sys.argv[1]
        output_dir = sys.argv[2] if len(sys.argv) > 2 else None
    except IndexError:
        print("Usage: python convert_to_ascii.py <video_path> [output_dir]")
        sys.exit(1)
    
    audio_thread = threading.Thread(target=play_audio, args=(video_path,), daemon=True)
    audio_thread.start()

    convert_video_to_ascii(video_path, output_dir)
