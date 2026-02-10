from .BaseController import BaseController
import os
class ProjectController(BaseController):
    def __init__(self):
        super().__init__()
    

    def get_project_path(self, project_id: str):
        return os.path.dirname(os.path.dirname(__file__))