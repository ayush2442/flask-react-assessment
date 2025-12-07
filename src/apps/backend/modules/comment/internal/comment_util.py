from modules.comment.internal.store.comment_model import CommentModel
from modules.comment.types import Comment


class CommentUtil:
    @staticmethod
    def convert_bson_to_comment(model: CommentModel) -> Comment:
        return Comment(
            id=model.id or "",
            task_id=model.task_id,
            text=model.text,
            created_at=model.created_at,
            updated_at=model.updated_at,
        )
