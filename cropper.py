import cv2
from PIL import Image
import os
from yt_dlp import YoutubeDL

# Guitar Tab Video Cropper

# Insert Guitar tab video that you want cropped
# I will be using Kenneth Accoustic Guitar video on the song "My Heart Will Go On"
video_url = "https://youtu.be/K5Nktt6_MO8?si=EnXyIMfgoj4ieLd3"

# Name of file where video is downloaded
video_file = "downloaded_video.mp4"

# Output folder
output_folder = "Kenneth Accoustic Guitar Screenshots"

# Name of output PDF file
pdf_output = "guitar_tabs.pdf"

# This number shows how many times a screenshot is taken
# 80 is pretty good
frame_interval = 90  # adjust as needed

# Step 1: Download video
ydl_opts = {
    'format': 'mp4',
    'outtmpl': video_file,
}

with YoutubeDL(ydl_opts) as ydl:
    ydl.download([video_url])

# Step 2: Prepare folder
os.makedirs(output_folder, exist_ok=True)

# Step 3: Open video
cap = cv2.VideoCapture(video_file)

frame_count = 0
image_paths = []
prev_crop = None

while True:
    ret, frame = cap.read()
    if not ret:
        break

    if frame_count % frame_interval == 0:
        height, width, _ = frame.shape

        # Crop bottom portion (adjust if needed)
        crop = frame[int(height * 0.65):height, 0:width]

        # Avoid duplicates
        if prev_crop is None or not (crop == prev_crop).all():
            img_path = os.path.join(output_folder, f"frame_{frame_count}.png")
            cv2.imwrite(img_path, crop)
            image_paths.append(img_path)
            prev_crop = crop

    frame_count += 1

cap.release()

# Step 4: Convert to PDF
images = [Image.open(img).convert("RGB") for img in image_paths]

if images:
    images[0].save(pdf_output, save_all=True, append_images=images[1:])

print("Done! PDF created:", pdf_output)