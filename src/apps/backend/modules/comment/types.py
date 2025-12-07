from dataclasses import dataclass
from datetime import datetime
from typing import Optional


@dataclass(frozen=True)
class Comment:
    id: str
    task_id: str
    text: str
    created_at: Optional[datetime]
    updated_at: Optional[datetime]


@dataclass(frozen=True)
class CreateCommentParams:
    task_id: str
    text: str


@dataclass(frozen=True)
class UpdateCommentParams:
    comment_id: str
    text: str
