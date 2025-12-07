from modules.application.errors import AppError


class CommentBadRequestError(AppError):
    def __init__(self, message: str) -> None:
        super().__init__(message=message, http_code=400, code="COMMENT_BAD_REQUEST")


class CommentNotFoundError(AppError):
    def __init__(self, message: str = "Comment not found") -> None:
        super().__init__(message=message, http_code=404, code="COMMENT_NOT_FOUND")


class TaskForCommentNotFoundError(AppError):
    def __init__(self, message: str = "Task not found for comment") -> None:
        super().__init__(message=message, http_code=404, code="TASK_FOR_COMMENT_NOT_FOUND")
