import os
import shutil
import logging
from datetime import datetime
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler
import config

class OrganizerHandler(FileSystemEventHandler):
    def on_created(self, event):
        # We only care about files being added, not folders
        if not event.is_directory:
            self.organize_file(event.src_path)

    def organize_file(self, file_path):
        try:
            filename = os.path.basename(file_path)
            file_ext = os.path.splitext(filename)[1].lower()
            
            # Default category if the extension isn't in our config
            dest_category = 'Others'

            # Pattern matching for category
            for category, extensions in config.FILE_CATEGORIES.items():
                if file_ext in extensions:
                    dest_category = category
                    break

            # Create destination folder path
            dest_folder = os.path.join(config.ORGANIZED_DIRECTORY, dest_category)
            os.makedirs(dest_folder, exist_ok=True)
            
            dest_path = os.path.join(dest_folder, filename)

            # Handle duplicate files by appending a timestamp
            if os.path.exists(dest_path):
                base, ext = os.path.splitext(filename)
                timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
                new_filename = f"{base}_{timestamp}{ext}"
                dest_path = os.path.join(dest_folder, new_filename)

            # Move the file
            shutil.move(file_path, dest_path)
            logging.info(f"FileOrganizer: Moved '{filename}' to {dest_category}")
            
        except Exception as e:
            logging.error(f"FileOrganizer Error moving {file_path}: {str(e)}")

def start_organizer():
    """Initializes and starts the folder monitoring."""
    event_handler = OrganizerHandler()
    observer = Observer()
    observer.schedule(event_handler, config.WATCH_DIRECTORY, recursive=False)
    observer.start()
    logging.info(f"FileOrganizer: Started continuous monitoring on {config.WATCH_DIRECTORY}")
    return observer