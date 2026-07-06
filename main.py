from fastapi import FastAPI,HTTPException,status
from pydantic import BaseModel
from datetime import datetime,timezone
app = FastAPI()

flights_db = [
    {"id": 1, "flight_number": "VN-213", "destination": "Da Nang", "available_seats": 45, "status": "scheduled", "created_at": "2026-07-01T06:00:00Z"},
    {"id": 2, "flight_number": "VJ-122", "destination": "Phu Quoc", "available_seats": 12, "status": "delayed", "created_at": "2026-07-01T07:30:00Z"}
]

class CreateFlight(BaseModel):
    flight_number:str
    destination:str
    available_seats:int

@app.get("/flights/{status}",tags=["flights"])
def get_flight(f_status:str):
    result = []
    found = False
    for flight in flights_db:
        if flight["status"].lower() == f_status.lower():
            found = True
            result.append(flight)
    if found:
        return{
                "status":200,
                "message":"Lấy danh sách chuyến bay thành công!",
                "data":result,

            }
    return{
        "message":"Lấy danh sách chuyến bay thành công!",
        "data":flights_db
    }
@app.post("/flights")
def add_new_flight(n_flight:CreateFlight):
    for flight in flights_db:
        if flight["flight_number"].lower() == n_flight.flight_number:
            raise HTTPException(
                status_code = status.HTTP_400_BAD_REQUEST,
                detail="Lỗi: Số hiệu chuyến bay này đã tồn tại trên hệ thống điều hành!",
            )
    if n_flight.destination.strip() == "":
        raise HTTPException(
            status_code = status.HTTP_400_BAD_REQUEST,
            detail = "Lỗi: Địa điểm không được để trống!"
        )
    if n_flight.available_seats < 1:
        raise HTTPException(
            status_code = status.HTTP_400_BAD_REQUEST,
            detail="Lỗi: số ghế phải bắt buộc và lớn hơn hoặc bằng 1!"
        )
    new_flight = {
        "id":len(flights_db) + 1,
        "flight_number":n_flight.flight_number,
        "destination":n_flight.destination,
        "available_seats":n_flight.available_seats,
        "status":"scheduled",
        "created_at":datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")
    }
    flights_db.append(new_flight)
    return {
        "statusCode": 201,
        "message": "Khởi tạo chuyến bay mới thành công!",
        "data":new_flight
    }
@app.delete("/flights/{flight_id}")
def delete_flight(flight_id):
    for flight in flights_db:
        if flight["flight_number"].lower() == flight_id.lower():
            flights_db.remove(flight)
            return{
                "statusCode": 200,
                "message": "Hủy chuyến bay thành công!"   
            }
    raise HTTPException(
        status_code = status.HTTP_404_NOT_FOUND,
        detail = "Lỗi: Không tìm thấy mã chuyến bay yêu cầu để hủy!"
    )
