from datetime import datetime

from fastapi import Depends
from app.domain.summary.summary_model import Summary

from app.utils.db import get_db


class SummaryRepository:
    def __init__(self, db):
        self.db = db

    def save_or_update_summary(self, summary, chat_id):
        obj = self.db.query(Summary).filter(Summary.chat_id == chat_id).first()

        if obj:
            obj.text = summary
        else:
            obj = Summary(text=summary, chat_id=chat_id, created_at=datetime.now(), updated_at=datetime.now())
            self.db.add(obj)

        self.db.commit()
        self.db.refresh(obj)
        return obj

    def get_summary(self, chat_id):
        summary = self.db.query(Summary).filter(Summary.chat_id == chat_id).first()
        return summary

def get_summary_repository(db=Depends(get_db)):
    return SummaryRepository(db)