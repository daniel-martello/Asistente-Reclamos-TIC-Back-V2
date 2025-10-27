from app.domain.log.log_model import Log
from app.domain.user.user_model import User
from app.utils.db import get_db
from fastapi import Depends


class LogRepository:

    def __init__(self, db):
        self.db = db

    def create_log(self, log):
        self.db.add(log)
        self.db.commit()
        self.db.refresh(log)
        return log

    def get_logs_by_chat_id(self, chat_id):
        logs = (
            self.db.query(Log, User)
            .join(User, Log.user_id == User.id)
            .filter(Log.chat_id == chat_id)
            .all()
        )
        return logs

def get_log_repository(db=Depends(get_db)):
    return LogRepository(db)