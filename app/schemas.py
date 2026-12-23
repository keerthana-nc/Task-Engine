# this file will contain how the task is recieved ( format ) and how it is responded (format).
# Pydantic - is a python library that enables data validation, parsing and serialization

from typing import Annotated, Literal
from uuid import UUID

from pydantic import BaseModel, HttpUrl, StringConstraints


# BaseModel is a class provided by Pydantic. By inheriting from it, your class gets built-in validation, parsing and serialization functionality.
class TaskRequest(BaseModel):  # what the client knows
    repo_url: HttpUrl
    goal: Annotated[
        str,
        StringConstraints(strip_whitespace=True, min_length=1, max_length=2000),
    ]  # Annotated means a str with extra rules attached.


class TaskResponse(BaseModel):
    task_id: UUID
    status: Literal["queued"]
