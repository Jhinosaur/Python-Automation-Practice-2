import requests

BASE_URL = "https://restful-booker.herokuapp.com/"

def test_create_token():
    payload = {
    "username" : "admin",
    "password" : "password123"
}
    response = requests.post(f"{BASE_URL}auth",data = payload)
    assert response.status_code == 200

def test_create_booking():
    payload = {
    "firstname" : "Jim",
    "lastname" : "Brown",
    "totalprice" : 111,
    "depositpaid" : True,
    "bookingdates" : {
        "checkin" : "2018-01-01",
        "checkout" : "2029-01-01"
    },
    "additionalneeds" : "Breakfast"
}
    response = requests.post(f"{BASE_URL}booking",json = payload)
    assert response.status_code == 200