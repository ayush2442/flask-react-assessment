from modules.comment.errors import CommentBadRequestError, TaskForCommentNotFoundError
from modules.comment.internal.comment_reader import CommentReader
from modules.comment.internal.comment_writer import CommentWriter
from modules.comment.types import Comment, CreateCommentParams, UpdateCommentParams
from modules.task.internal.task_reader import TaskReader


class CommentService:
    _reader = CommentReader()
    _writer = CommentWriter()
    _task_reader = TaskReader()

    @staticmethod
    def list_comments_by_task(task_id: str) -> list[Comment]:
        if not CommentService._task_reader.exists_by_id(task_id):
            raise TaskForCommentNotFoundError()
        return CommentService._reader.list_by_task_id(task_id)

    @staticmethod
    def create_comment(params: CreateCommentParams) -> Comment:
        if not params.text or not params.text.strip():
            raise CommentBadRequestError("Comment text cannot be empty")

        if not CommentService._task_reader.exists_by_id(params.task_id):
            raise TaskForCommentNotFoundError()

        return CommentService._writer.create(task_id=params.task_id, text=params.text.strip())

    @staticmethod
    def update_comment(params: UpdateCommentParams) -> Comment:
        if not params.text or not params.text.strip():
            raise CommentBadRequestError("Comment text cannot be empty")
        return CommentService._writer.update(comment_id=params.comment_id, text=params.text.strip())

    @staticmethod
    def delete_comment(comment_id: str) -> None:
        CommentService._writer.delete(comment_id=comment_id)
