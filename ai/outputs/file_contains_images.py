from pydantic import BaseModel

class FileContainsImages(BaseModel):
    does_file_contain_images: bool
    reasoning: str