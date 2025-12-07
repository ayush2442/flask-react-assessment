from typing import List

from modules.comment.internal.comment_util import CommentUtil
from modules.comment.internal.store.comment_model import CommentModel
from modules.comment.internal.store.comment_repository import CommentRepository
from modules.comment.types import Comment
from modules.comment.errors import CommentNotFoundError


class CommentReader:
    def __init__(self) -> None:
        self._repo = CommentRepository()

    def list_by_task_id(self, task_id: str) -> List[Comment]:
        docs = self._repo.collection().find({"task_id": task_id}).sort("created_at", 1)
        models = [CommentModel.from_bson(doc) for doc in docs]
        return [CommentUtil.convert_bson_to_comment(m) for m in models]

    def get_by_id(self, comment_id: str) -> Comment:
        doc = self._repo.collection().find_one({"_id": self._repo.to_object_id(comment_id)})
        if not doc:
            raise CommentNotFoundError()
        model = CommentModel.from_bson(doc)
        return CommentUtil.convert_bson_to_comment(model)
