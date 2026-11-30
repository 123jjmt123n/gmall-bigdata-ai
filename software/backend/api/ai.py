from fastapi import APIRouter
from op import aiOp
router = APIRouter()
# portrait of 5 demo user
@router.get('/getUserPortrait')
async def getUserPortraIt():
    return aiOp.userPortraIt()
