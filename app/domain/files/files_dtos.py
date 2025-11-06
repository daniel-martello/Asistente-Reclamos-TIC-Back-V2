from typing import List

from pydantic import BaseModel

class FileInput(BaseModel):
    name: str
    gpt_storage_file_id: str

class FilesInputDto(BaseModel):
    chat_id: str
    file_list: List[FileInput]

class FileDeleteInput(BaseModel):
    id: int

class FilesDeleteInputDto(BaseModel):
    chat_id: str
    file_list: List[FileDeleteInput]

class FileDTO:
    def __init__(self, id, chat_id, name, gpt_storage_file_id, blob_read_url):
        self.id = id
        self.name = name
        self.chat_id = chat_id
        self.gpt_storage_file_id = gpt_storage_file_id
        self.blob_read_url = blob_read_url


    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'chat_id': self.chat_id,
            'gpt_storage_file_id': self.gpt_storage_file_id,
            'blob_read_url': self.blob_read_url
        }