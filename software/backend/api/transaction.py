from fastapi import APIRouter
from op import transactionOp
from op.db import CUR_DAY
router = APIRouter()
@router.get('/getComprehensiveStatistics')
async def getComprehensIveStatIstIcs():
    return transactionOp.getTradeComprehensIve(CUR_DAY, 1)
# two map api, front end not use yet
@router.get('/getOrderCount')
async def getOrderCount():
    return transactionOp.getOrderCount(CUR_DAY, 30)
@router.get('/getOrderMoney')
async def getOrderMoney():
    return transactionOp.getOrderMoney(CUR_DAY, 30)
