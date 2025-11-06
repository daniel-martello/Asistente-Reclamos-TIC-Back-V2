from fastapi import Depends

from app.blob_storage.file_url_dto import FileUrlDto
from app.domain.chat.chat_repository import get_chat_repository
from app.domain.files.files_repository import get_file_repository
from app.domain.log.log_model import Log, Event_type
from app.domain.log.log_service import get_log_service
from app.domain.user.user_service import get_user_service
from app.exceptions import NotFoundException
from app.domain.files.files_dtos import FilesInputDto, FileDTO, FilesDeleteInputDto
from app.blob_storage.generate_url_functions import get_upload_sas_url, get_read_sas_url, delete_file_from_container


class FilesService:

    def __init__(self, file_repository, chat_repository, user_service, log_service):
        self.file_repository = file_repository
        self.chat_repository = chat_repository
        self.user_service = user_service
        self.log_service = log_service

    def save_files(self, files: FilesInputDto, user_auth0_id):
        uploaded_files = []
        if not self.chat_repository.get_chat_by_id(files.chat_id):
            raise NotFoundException('Chat con id {} no encontrado'.format(files.chat_id))
        for file in files.file_list:
            uploaded_file = self.file_repository.save_file(file, files.chat_id)
            uploaded_files.append({'name': uploaded_file.name, 'id': uploaded_file.id,
                                   'gpt_storage_file_id': uploaded_file.gpt_storage_file_id})
        user_id = self.user_service.get_user_id_by_auth0_id(user_auth0_id)
        log = Log('subió {} archivo(s)'.format(len(files.file_list)), user_id, files.chat_id, Event_type.FILE_UPLOAD)
        self.log_service.create_log(log)

        files_upload_url = self.get_file_upload_url_dtos(files.file_list)
        return files_upload_url

    def delete_files(self, files: FilesDeleteInputDto, user_auth0_id):
        if not self.chat_repository.get_chat_by_id(files.chat_id):
            raise NotFoundException('Chat con id {} no encontrado'.format(files.chat_id))
        for file in files.file_list:
            file_in_db = self.file_repository.get_file(file.id)
            if file_in_db:
                file_gpt_storage_id = file_in_db.gpt_storage_file_id
                delete_file_from_container(file_gpt_storage_id)
                self.file_repository.delete_file(file.id)
            else:
                raise NotFoundException('Archivo con nombre {} no encontrado'.format(file.name))
        user_id = self.user_service.get_user_id_by_auth0_id(user_auth0_id)
        log = Log('eliminó {} archivo(s)'.format(len(files.file_list)), user_id, files.chat_id, Event_type.FILE_DELETE)
        self.log_service.create_log(log)
        return {'message': 'Archivo(s) eliminado(s) exitosamente'}

    def get_files_by_chat_id(self, chat_id):
        if not self.chat_repository.get_chat_by_id(chat_id):
            raise NotFoundException('Chat con id {} no encontrado'.format(chat_id))
        files = self.file_repository.get_files_by_chat_id(chat_id)
        return [FileDTO(
            f.id,
            f.chat_id,
            f.name,
            f.gpt_storage_file_id,
            self.get_file_read_url_dtos(f))
            .to_dict() for f in files]

    def get_files_storage_ids_by_chat_id(self, chat_id):
        if not self.chat_repository.get_chat_by_id(chat_id):
            raise NotFoundException('Chat con id {} no encontrado'.format(chat_id))
        files = self.file_repository.get_files_by_chat_id(chat_id)
        return [f.gpt_storage_file_id for f in files]

    def get_file_upload_url_dtos(self, file_list):
        file_url_dtos = []
        for file in file_list:
            file_gpt_id = file.gpt_storage_file_id
            url = get_upload_sas_url(file_gpt_id)
            dto = FileUrlDto(gpt_storage_id=file_gpt_id, upload_url=url).to_dict()
            file_url_dtos.append(dto)
        return file_url_dtos

    def get_file_read_url_dtos(self, file):
        file_gpt_id = file.gpt_storage_file_id
        return get_read_sas_url(file_gpt_id)


def get_file_service(file_repo=Depends(get_file_repository), chat_repo=Depends(get_chat_repository),
                     user_service=Depends(get_user_service), log_service=Depends(get_log_service)):
    return FilesService(file_repo, chat_repo, user_service, log_service)
