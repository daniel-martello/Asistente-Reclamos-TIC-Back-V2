from fastapi import Depends

from app.domain.chat.chat_repository import get_chat_repository
from app.domain.files.files_repository import get_file_repository
from app.exceptions import NotFoundException
from app.domain.files.files_dtos import FilesInputDto, FileDTO, FilesDeleteInputDto


class FilesService:

    def __init__(self, file_repository, chat_repository):
        self.file_repository = file_repository
        self.chat_repository = chat_repository

    def save_files(self, files:FilesInputDto):
        uploaded_files = []
        if not self.chat_repository.get_chat_by_id(files.chat_id):
            raise NotFoundException('Chat con id {} no encontrado'.format(files.chat_id))
        for file in files.file_list:
            uploaded_file = self.file_repository.save_file(file, files.chat_id)
            uploaded_files.append({'name': uploaded_file.name, 'id': uploaded_file.id, 'gpt_storage_file_id': uploaded_file.gpt_storage_file_id})
        return uploaded_files


    def delete_files(self, files:FilesDeleteInputDto):
        if not self.chat_repository.get_chat_by_id(files.chat_id):
            raise NotFoundException('Chat con id {} no encontrado'.format(files.chat_id))
        for file in files.file_list:
            file_in_db = self.file_repository.get_file(file.id)
            if file_in_db:
                self.file_repository.delete_file(file.id)
            else:
                raise NotFoundException('Archivo con nombre {} no encontrado'.format(file.name))
        return {'message': 'Archivo(s) eliminado(s) exitosamente'}

    def get_files_by_chat_id(self, chat_id):
        if not self.chat_repository.get_chat_by_id(chat_id):
            raise NotFoundException('Chat con id {} no encontrado'.format(chat_id))
        files = self.file_repository.get_files_by_chat_id(chat_id)
        return [FileDTO(f.id, f.chat_id, f.name, f.gpt_storage_file_id).to_dict() for f in files]

    def get_files_storage_ids_by_chat_id(self, chat_id):
        if not self.chat_repository.get_chat_by_id(chat_id):
            raise NotFoundException('Chat con id {} no encontrado'.format(chat_id))
        files = self.file_repository.get_files_by_chat_id(chat_id)
        return [f.gpt_storage_file_id for f in files]


def get_file_service(file_repo=Depends(get_file_repository), chat_repo=Depends(get_chat_repository)):
    return FilesService(file_repo, chat_repo)