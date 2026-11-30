from fastapi import APIRouter
from op import flowOp
from op.db import CUR_DAY
router = APIRouter()
@router.get('/getVisitorsTest')
async def getVIsItorsTest():
    return [1, 2, 3]
@router.get('/getDayVisitors1')
async def getDayVIsItors1():
    return flowOp.dayVIsItors(CUR_DAY, 1)
@router.get('/getDayVisitors7')
async def getDayVIsItors7():
    return flowOp.dayVIsItors(CUR_DAY, 7)
@router.get('/getDayVisitors30')
async def getDayVIsItors30():
    return flowOp.dayVIsItors(CUR_DAY, 30)
@router.get('/getSvCount')
async def getSvCount():
    return flowOp.getSvCount(CUR_DAY, 1)
@router.get('/getApCount')
async def getApCount():
    return flowOp.getApCount(CUR_DAY, 1)
# avg session stay time of each channel today
@router.get('/getAds')
async def getAds():
    return flowOp.getAvgDuratIon(CUR_DAY, 1)
@router.get('/getBounceRate')
async def getBounceRate():
    return flowOp.getBounceRate(CUR_DAY, 1)
# page path, data for sankey
@router.get('/getRoute')
async def getRoute():
    return flowOp.getRoute(CUR_DAY, 1)
# channel flow page: visitor, session, stay time, page count, bounce rate
@router.get('/getChannelFlow')
async def getChanneLFLow():
    return [f(CUR_DAY, 1) for f in [flowOp.dayVIsItors, flowOp.getSvCount, flowOp.getAvgDuratIon, flowOp.getApCount, flowOp.getBounceRate]]
