import os
import shutil
import datetime
import schedule

source_dir = "C:\\Users\\HP\\Pictures\\Screenshots"
destination_dir = r"C:\Users\HP\Pictures\ScreenshotBackups"

def copy_folder_to_directory(source, dest):
    today = datetime.date.today()
    dest_dir = os.path.join(dest, str(today))

    try:
        shutil.copytree(
            source,
            dest_dir,
            ignore=shutil.ignore_patterns("Backup"),
        )
        print(f"Floder copied to : {dest_dir}")
    except FileExistsError:
        print(f"File already exists in {dest_dir}")

schedule.every().day().at("18:55").do(lambda : copy_folder_to_directory(source_dir, destination_dir))

# copy_folder_to_directory(source_dir, destination_dir)