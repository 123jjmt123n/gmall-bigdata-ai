from fastapi import APIRouter
from op import promoOp
from op.db import CUR_DAY
# mounted at /activity and /coupon in main.py
actIvIty, coupon = APIRouter(), APIRouter()
@actIvIty.get('/getReduceRate')
async def getActIvItyRate():
    return promoOp.getActIvItyRate(CUR_DAY)
@coupon.get('/getReduceRate')
async def getCouponRate():
    return promoOp.getCouponRate(CUR_DAY)
