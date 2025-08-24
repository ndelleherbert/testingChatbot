from pydantic import BaseModel


class Request_Chat(BaseModel):
    """
    Request model for chat messages.
    """
    message: str


class Respond_Chat(BaseModel):
    reply: str