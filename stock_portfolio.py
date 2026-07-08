#import os
import shutil
from datetime import datetime

source_folder = r"C:\Users\Jasmin\Desktop\Test_Images"
destination_folder = r"C:\Users\Jasmin\Desktop\Moved_Images"
log_file = "task3_log.txt"

def log(msg):
    with open(log_file, "a") as f:
        f.write(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] {msg}\n")

if not os.path.exists(destination_folder):
    os.makedirs(destination_folder)

count = 0
for file in os.listdir(source_folder):
    if file.lower().endswith(".jpg"):
        shutil.move(os.path.join(source_folder, file), os.path.join(destination_folder, file))
        log(f"Moved: {file}")
        count += 1
        print(f"Moved: {file}")

print(f"Done! {count} files moved")
log(f"Total moved: {count}"