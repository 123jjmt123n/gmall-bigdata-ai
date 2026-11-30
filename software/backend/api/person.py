from fastapi import APIRouter
router = APIRouter()
# demo api to check server is up
@router.get('/')
async def heLLo():
    return 'hellow world!'
@router.get('/getUsers')
async def getUsers():
    return [123434, 18, 17]
@router.get('/getAdd')
async def getAdd(a: int = 0, b: int = 0):
    return a + b
