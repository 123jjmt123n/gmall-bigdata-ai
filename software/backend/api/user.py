from fastapi import APIRouter
from op import userOp
from op.db import CUR_DAY
router = APIRouter()
# offline metric: churn, back, new, active user
@router.get('/getUserChange')
async def getUserChange():
    return userOp.userChange(CUR_DAY, 1)
@router.get('/getRetentionRate')
async def getRetentIonRate():
    return userOp.userRetentIonRate(CUR_DAY)
# user action funnel
@router.get('/getUserAct')
async def getUserAct():
    return userOp.userActFunneL(CUR_DAY, 1)
# new order user and new payment user
@router.get('/getUserTrade')
async def getUserTrade():
    return [{'type': 'bar', 'name': 'UserTrade', 'data': [['kind', 'count']] + userOp.newBuyerStat(CUR_DAY, 1)}]
