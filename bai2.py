from fastapi import FastAPI, HTTPException, status, Request
from pydantic import BaseModel
from fastapi.responses import JSONResponse

from datetime import datetime
from enum import Enum

app = FastAPI()

orders_db = [
    {"id": 1, "customer_name": "Nguyen Van A", "status": "PENDING"},
    {"id": 2, "customer_name": "Tran Thi B", "status": "SHIPPING"},
]


# Hàm tra về response chung
def api_response(statusCode: int, message: str, data=None, error=None, path=""):
    return JSONResponse(
        status_code=statusCode,
        content={
            "status": statusCode,
            "message": message,
            "data": data,
            "error": error,
            "path": path,
            "timestamp": datetime.now().isoformat(),
        },
    )


class OrderStatus(str, Enum):
    PENDING = "PENDING"
    SHIPPING = "SHIPPING"
    DELIVERED = "DELIVERED"


class StatusUpdate(BaseModel):
    status: OrderStatus


@app.get("/orders/{order_id}")
def get_order(order_id: int, request: Request):
    order = next((o for o in orders_db if o["id"] == order_id), None)

    if order is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Không tìm thấy"
        )

    return api_response(status.HTTP_200_OK, "Thành công", order, path=request.url.path)


@app.put("/orders/{order_id}/status")
def update_order_status(order_id: int, data: StatusUpdate ,  request: Request):
    order = next((o for o in orders_db if o["id"] == order_id), None)

    if not order:
        print("Order not found!")

    if order:
        order["status"] = data.status

    if order is None:
        raise HTTPException(
            status_code=404,
            detail="Order not found"
        )

    # Cập nhật
    order["status"] = data.status.value

    # Đúng thì return
    return api_response(
        status_code=200,
        message="Update status successfully",
        data=order,
        path=request.url.path
    )