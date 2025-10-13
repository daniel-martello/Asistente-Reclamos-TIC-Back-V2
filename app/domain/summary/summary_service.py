from fastapi import Depends

from app.ai.runner import agent_run
from app.domain.files.files_service import get_file_service
from app.domain.summary.summary_repository import get_summary_repository


class SummaryService:
    def __init__(self, summary_repository, file_service):
        self.summary_repository = summary_repository
        self.file_service = file_service

    def get_summary_by_chat_id(self, chat_id):
        summary_object =  self.summary_repository.get_summary(chat_id)
        if not summary_object:
            return {'summary': ''}, 200
        return {'summary': summary_object.text}, 200


    async def update_summary(self, chat_id):
        files = self.file_service.get_files_storage_ids_by_chat_id(chat_id)
        ai_response = await agent_run('', files, 'summary')
        self.summary_repository.save_or_update_summary(ai_response, chat_id)
        return {'message': 'Resumen actualizado exitosamente', 'summary': ai_response}, 200


def get_summary_service(summary_repo=Depends(get_summary_repository), file_service=Depends(get_file_service)):
    return SummaryService(summary_repo, file_service)