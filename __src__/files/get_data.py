from pathlib import Path
import os

def _get_frame_list(self, directory_path: Path, extension: str = ".png"):
    """Load image paths from a directory."""
    self.frame_list = []
    for root, _dirs, files in os.walk(directory_path):
        for file in files:
            if file.endswith(extension):
                self.frame_list.append(os.path.join(root, file))
    if not self.frame_list:
        raise RuntimeError(f"No dummy frames found in {directory_path}")

