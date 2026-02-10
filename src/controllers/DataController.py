from .BaseController import BaseController
from fastapi import UploadFile

from models import ResponseStatus
class DataController(BaseController):
    def __init__(self):
        super().__init__()
        self.file_scale = 1024 * 1024  # Convert MB to bytes
    def validate_file(self, file:UploadFile):
        # Check file type
        if file.content_type not in self.settings.FILE_ALLOWED_EXTENSIONS:
            return False, ResponseStatus.FILE_TYPE_NOT_ALLOWED.value
        
        # Check file size
        # file_size_mb = len(file.file.read()) / (1024 * 1024)  # Convert bytes to MB
        # file.file.seek(0)  # Reset file pointer after reading
        # if file_size_mb > self.settings.FILE_MAX_SIZE_MB:
        #     return False, f"File size exceeds the maximum limit of {self.settings.FILE_MAX_SIZE_MB} MB."
        
        if file.size > self.settings.FILE_MAX_SIZE_MB * self.file_scale:
            return False, ResponseStatus.FILE_SIZE_EXCEEDS_LIMIT.value

        return True, ResponseStatus.FILE_VALIDATION_SUCCESS.value