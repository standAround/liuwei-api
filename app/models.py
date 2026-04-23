from pydantic import BaseModel

class LiuWeiResponse(BaseModel):
    name: str
    gender: str