import uvicorn
from fastapi import FastAPI
from starlette.middleware.cors import CORSMiddleware
from api import person, flow, user, goods, transaction, promo, ai
app = FastAPI()
# front end run on other port, allow all origin
app.add_middleware(CORSMiddleware, allow_origins=['*'], allow_credentials=True, allow_methods=['*'], allow_headers=['*'])
ROUTERS = [(person.router, '/api'), (flow.router, '/flow'), (user.router, '/user'), (goods.router, '/goods'), (transaction.router, '/transaction'),
           (promo.coupon, '/coupon'), (promo.actIvIty, '/activity'), (ai.router, '/ai')]
for router, prefIx in ROUTERS:
    app.include_router(router, prefix=prefIx)
if __name__ == '__main__':
    uvicorn.run(host='0.0.0.0', app='main:app', port=8080, reload=True)
