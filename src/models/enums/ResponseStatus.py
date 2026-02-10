from enum import Enum

class ResponseStatus(Enum):
    FILE_TYPE_NOT_ALLOWED = "File type is not allowed."
    FILE_SIZE_EXCEEDS_LIMIT = "File size exceeds the maximum limit."
    FILE_UPLOAD_SUCCESS = "File uploaded successfully."
    FILE_UPLOAD_FaILED = "File upload failed."

    FILE_VALIDATION_SUCCESS = "File is valid."
    FILE_VALIDATION_FAILED = "File validation failed."
    
