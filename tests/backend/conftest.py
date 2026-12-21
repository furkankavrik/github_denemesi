import pytest
import requests

@pytest.fixture(scope="session")# scope option is used to make sure how many time fixture is executed.
def auth():# We create a token here and we always create a brand new token
    """Return the authentication token value  required for CRUD operations"""
    base_url2 ="https://restful-booker.herokuapp.com"
    head = {"Content-Type": "application/json"}
    data ={
        "username" : "admin",
        "password" : "password123"
    }
    response_auth = requests.post(f"{base_url2}/auth", json=data,headers=head)
    print(f"Status code for AUTH operation:{response_auth.status_code}\n")
    result=response_auth.json()
    print(f"\ngenerated token is:{result["token"]}\n")
    return result["token"]



@pytest.fixture
def res_code():
    """Return the meaning of API response code"""
    def _meaning(code:int):
        match code:
            case 200:meaning = f"{code} -> OK"
            case 201:meaning = f"{code} -> Created"
            case 204:meaning = f"{code} -> No Content"
            case 400:meaning = f"{code} -> Bad Request"
            case 401:meaning = f"{code} -> Unauthorized"
            case 403:meaning = f"{code} -> Forbidden"
            case 404:meaning = f"{code} -> Not Found"
            case 405:meaning = f"{code} -> Method Not Allowed"
            case 500:meaning = f"{code} -> Internal Server Error"
            case 502:meaning = f"{code} -> Bad Gateway"
            case 503:meaning = f"{code} -> Service Unavailable"
            case _:meaning = f"{code} -> Unknown Code"
            
        return meaning
    
    return _meaning
    