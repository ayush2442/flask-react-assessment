from datetime import datetime

from modules.comment.internal.comment_util import CommentUtil
from modules.comment.internal.store.comment_model import CommentModel
from modules.comment.internal.store.comment_repository import CommentRepository
from modules.comment.types import Comment
from modules.comment.errors import CommentNotFoundError


class CommentWriter:
    def __init__(self) -> None:
        self._repo = CommentRepository()

    def create(self, task_id: str, text: str) -> Comment:
        now = datetime.utcnow()
        doc = {
            "task_id": task_id,
            "text": text,
            "created_at": now,
            "updated_at": now,
        }
        result = self._repo.collection().insert_one(doc)
        inserted = self._repo.collection().find_one({"_id": result.inserted_id})
        model = CommentModel.from_bson(inserted)
        return CommentUtil.convert_bson_to_comment(model)

    def update(self, comment_id: str, text: str) -> Comment:
        now = datetime.utcnow()
        result = self._repo.collection().find_one_and_update(
            {"_id": self._repo.to_object_id(comment_id)},
            {"$set": {"text": text, "updated_at": now}},
            return_document=True,
        )
        if not result:
            raise CommentNotFoundError()
        model = CommentModel.from_bson(result)
        return CommentUtil.convert_bson_to_comment(model)

    def delete(self, comment_id: str) -> None:
        res = self._repo.collection().delete_one({"_id": self._repo.to_object_id(comment_id)})
        if res.deleted_count == 0:
            raise CommentNotFoundError()
