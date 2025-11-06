from fastapi import Depends

from app.ai.runner import agent_run
from app.domain.chat.chat_service import get_chat_service
from app.domain.files.files_service import get_file_service
from app.domain.log.log_model import Log, Event_type
from app.domain.log.log_service import get_log_service
from app.domain.summary.summary_repository import get_summary_repository
from app.domain.user.user_service import get_user_service


class SummaryService:
    def __init__(self, summary_repository, file_service, user_service, log_service, chat_service):
        self.summary_repository = summary_repository
        self.file_service = file_service
        self.user_service = user_service
        self.log_service = log_service
        self.chat_service = chat_service

    def get_summary_by_chat_id(self, chat_id):
        summary_object =  self.summary_repository.get_summary(chat_id)
        if not summary_object:
            return {'summary': ''}, 200
        return {'summary': summary_object.text}, 200


    async def update_summary(self, chat_id, user_auth0_id):
        files = self.file_service.get_files_storage_ids_by_chat_id(chat_id)
        chat = self.chat_service.get_chat_by_id(chat_id)
        if not chat:
            return {'message': 'Chat no encontrado'}, 404
        ai_response = await agent_run('', files, 'summary', chat["id"], chat["vector_store_id"])
        self.summary_repository.save_or_update_summary(ai_response, chat_id)
        user_id = self.user_service.get_user_id_by_auth0_id(user_auth0_id)
        log = Log('generó un resumen del chat', user_id, chat_id, Event_type.MADE_SUMMARY)
        self.log_service.create_log(log)
        return {'message': 'Resumen actualizado exitosamente', 'summary': ai_response}, 200


def get_summary_service(summary_repo=Depends(get_summary_repository), file_service=Depends(get_file_service), user_service=Depends(get_user_service), log_service=Depends(get_log_service), chat_service=Depends(get_chat_service)):
    return SummaryService(summary_repo, file_service, user_service, log_service, chat_service)