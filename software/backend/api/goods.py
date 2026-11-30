from fastapi import APIRouter
from op import goodsOp
from op.db import CUR_DAY
router = APIRouter()
@router.get('/getGoodsRepeat')
async def getGoodsRepeat():
    return goodsOp.getRepeatRate(CUR_DAY, 30)
@router.get('/getBrandTrade')
async def getBrandTrade():
    return goodsOp.getRepeatRate(CUR_DAY, 30)
# brand 30 days, category 7 days
@router.get('/getKindAndBrand')
async def getKIndAndBrand():
    return [goodsOp.getBrandOrders(CUR_DAY, 30), goodsOp.getBrandPeopLe(CUR_DAY, 30), goodsOp.getKIndOrders(CUR_DAY, 7), goodsOp.getKIndPeopLe(CUR_DAY, 7)]
# 4 cart top chart + brand refund + category refund
@router.get('/getTops')
async def getTops():
    return goodsOp.getTopShoppIngCart(CUR_DAY) + [goodsOp.getTopBrandRefund(CUR_DAY, 30), goodsOp.getTopKIndRefund(CUR_DAY, 7)]
