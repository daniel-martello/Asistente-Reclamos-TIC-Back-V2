

from app.utils.db import get_db
from fastapi import Depends
from .files_model import File

class FileRepository:

    def __init__(self, db):
        self.db = db

    def save_file(self, file, chat_id):
        file = File(
            name=file.name,
            chat_id=chat_id,
            gpt_storage_file_id=file.gpt_storage_file_id,
        )
        self.db.add(file)
        self.db.commit()
        self.db.refresh(file)
        return file

    def get_file(self, file_id):
        file = self.db.get(File, file_id)
        if not file:
            return None
        return file

    def delete_file(self, file):
        file_in_db = self.db.get(File, file.id)
        self.db.delete(file_in_db)
        self.db.commit()
        return file_in_db

def get_file_repository(db=Depends(get_db)):
    return FileRepository(db)