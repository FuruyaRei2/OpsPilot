from fastapi import FastAPI


app = FastAPI(
    title="Order Service",
    description="OpsPilot 电商订单微服务",
    version="1.0.0"
)


@app.get("/health")
async def health_check():
    return {
        "service": "order-service",
        "status": "healthy"
    }