import os
from werkzeug.utils import secure_filename
from config.config import Config

def save_thumbnail(file):
    filename = secure_filename(file.filename)

    os.makedirs(Config.UPLOAD_FOLDER, exist_ok=True)
    file_path = os.path.join(Config.UPLOAD_FOLDER, filename)
    file.save(file_path)

    return file_path