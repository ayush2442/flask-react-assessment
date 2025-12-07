from dataclasses import dataclass
from datetime import datetime
from typing import Any, Dict, Optional

from modules.application.base_model import BaseModel  # matches architecture docs


@dataclass
class CommentModel(BaseModel):
    id: Optional[str]
    task_id: str
    text: str
    created_at: Optional[datetime]
    updated_at: Optional[datetime]

    @staticmethod
    def get_collection_name() -> str:
        return "comments"

    @staticmethod
    def from_bson(bson: Dict[str, Any]) -> "CommentModel":
        _id = str(bson.get("_id")) if bson.get("_id") is not None else None
        return CommentModel(
            id=_id,
            task_id=str(bson.get("task_id")),
            text=bson.get("text", ""),
            created_at=bson.get("created_at"),
            updated_at=bson.get("updated_at"),
        )
