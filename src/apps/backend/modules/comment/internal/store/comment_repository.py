from typing import Any, Dict, Mapping

from modules.application.repository import ApplicationRepository
from modules.comment.internal.store.comment_model import CommentModel


class CommentRepository(ApplicationRepository):
    def get_collection_name(self) -> str:
        return CommentModel.get_collection_name()

    def get_json_schema(self) -> Mapping[str, Any]:
        return {
            "bsonType": "object",
            "required": ["task_id", "text"],
            "properties": {
                "task_id": {"bsonType": "string"},
                "text": {"bsonType": "string"},
                "created_at": {"bsonType": ["date", "null"]},
                "updated_at": {"bsonType": ["date", "null"]},
            },
        }
