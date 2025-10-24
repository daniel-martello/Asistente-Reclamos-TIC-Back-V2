from fastapi import Depends

from app.domain.log.log_repository import get_log_repository


class LogService:

    def __init__(self, logging_repository):
        self.logging_repository = logging_repository

    def create_log(self, log):
        if not log.chat_id:
            return
        self.logging_repository.create_log(log)

    def get_logs_by_chat_id(self, chat_id):
        logs = self.logging_repository.get_logs_by_chat_id(chat_id)
        return [{
            "id": log.Log.id,
            "description": log.Log.description,
            "chat_id": log.Log.chat_id,
            "event_type": log.Log.event_type,
            "timestamp": log.Log.created_at,
            "user_name": log.User.name,
            "user_last_name": log.User.last_name
        } for log in logs]



def get_log_service(log_repository = Depends(get_log_repository)):
    return LogService(log_repository)