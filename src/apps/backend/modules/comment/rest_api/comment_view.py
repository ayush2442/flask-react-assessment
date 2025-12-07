from dataclasses import asdict
from flask import jsonify, request
from flask.views import MethodView

from modules.comment.comment_service import CommentService
from modules.comment.types import CreateCommentParams, UpdateCommentParams


class CommentView(MethodView):
    def get(self, task_id: str) -> tuple:
        comments = CommentService.list_comments_by_task(task_id)
        return jsonify([asdict(c) for c in comments]), 200

    def post(self, task_id: str) -> tuple:
        data = request.get_json(force=True) or {}
        params = CreateCommentParams(task_id=task_id, text=data.get("text", ""))
        comment = CommentService.create_comment(params=params)
        return jsonify(asdict(comment)), 201

    def put(self, comment_id: str) -> tuple:
        data = request.get_json(force=True) or {}
        params = UpdateCommentParams(comment_id=comment_id, text=data.get("text", ""))
        updated = CommentService.update_comment(params=params)
        return jsonify(asdict(updated)), 200

    def delete(self, comment_id: str) -> tuple:
        CommentService.delete_comment(comment_id=comment_id)
        return "", 204
