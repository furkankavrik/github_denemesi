
import pytest
import requests
import time
from pprint import pprint
from rich import print_json# Alternative tool for print to have better representation especially api responses.
from rich.console import Console



def test_get(base_url, res_code):#base_url is a built
    print(f"\n BASE URL: {base_url}")
    response = requests.get(base_url +"/posts") # That is how we retrieve data with  get functinon
    # print(f"response with onlt get option: {response.status_code}")
    # print(response.text)
    # print(response.json())
    response1 = response = requests.get(base_url +"/posts/5")# That is how we retriieve data with path paramether '/5'.
    # print(f"\nresponse1 with get + path param. option: {response1.status_code}")
    # print(f"\nresponse1 with onlt get option: {response1.status_code}")
    print(f"\nresponse1 with onlt get option: {res_code(response1.status_code)}")


@pytest.mark.parametrize("id", [5, 3, 65])# This is a parametrized marker and it's decorator for following test
def test_get_users (base_url, id, res_code):
    response = requests.get(f"{base_url}/posts/{id}")
    print(f"\n\n\nResponse_{id} : {res_code(response.status_code)}\n{response.text}")
    print(response.json()["title"])#This is how we show each item in response


# website used for post/put/patch/delete
# https://restful-booker.herokuapp.com/apidoc/index.html?utm_source=chatgpt.com
base_url2 ="https://restful-booker.herokuapp.com"


# def test_auth():# I normally create a token here but I moved the code to the conftest file of api test.
#     head = {"Content-Type": "application/json"}
#     data ={
#         "username" : "admin",
#         "password" : "password123"
#     }
#     response_auth = requests.post(f"{base_url2}/auth", json=data,hea ders=head)
#     print(f"\nResponse code: {response_auth.status_code}")
#     result=response_auth.json()
#     print(result["token"])
#     return result["token"]

@pytest.mark.order(1)
@pytest.mark.komple
def test_post(cache, res_code):# We created new customer here
    head = {
        "Accept" :"application/json",
        "Content-Type": "application/json"
    }
    data = {
    "firstname" : "TOM",
    "lastname" : "Riddle",
    "totalprice" : 111,
    "depositpaid" : True,
    "bookingdates" : {
        "checkin" : "2018-01-01",
        "checkout" : "2019-01-01"
    },
    "additionalneeds" : "Breakfast"
    }
    response2 = requests.post(f"{base_url2}/booking", json = data, headers=head)
    print(f"\nresponse for the post option: {res_code(response2.status_code)}")
    data=response2.json()
    item= data["bookingid"]
    cache.set("item_no",item)# We need the item number in a cache memory to be able use it in DIFFERENT session.   
    print(f"\nCreated item No:{item}\n")
    time.sleep(5)
    # Console().print(data)# This is how we use Rich python package.

@pytest.mark.order(2)
@pytest.mark.komple
def test_put(auth, cache,res_code):# We will delete the created item and receive code 201
    headers = {
    "Accept" :"application/json",
    "Content-Type": "application/json",
    "Cookie": f"token={auth}"
    }
    updated_data = {
    "firstname" : "FURKAN",# I updated Name 
    "lastname" : "Riddle",
    "totalprice" : 111,
    "depositpaid" : True,
    "bookingdates" : {
        "checkin" : "2018-01-01",
        "checkout" : "2019-01-01"
    },
    "additionalneeds" : "Breakfast and SUCUK"# I updated breakfast option
    }
    item_number = cache.get("item_no",None)#We retrive item number in a cache memory to be able use it in DIFFERENT session.
    response = requests.put(f"{base_url2}/booking/{item_number}",json=updated_data, headers=headers)
    print(f"Status code for PUT operation:{res_code(response.status_code)}\n")
    time.sleep(5)


@pytest.mark.order(3)
@pytest.mark.komple
def test_patch(auth, cache, res_code):# We will delete the created item and receive code 201
    headers = {
    "Accept" :"application/json",
    "Content-Type": "application/json",
    "Cookie": f"token={auth}"
    }
    partly_updated_data = {
    "firstname" : "JOHN",# I updated Name 
    "lastname" : "WICK",
    }
    item_number = cache.get("item_no",None)#We retrive item number in a cache memory to be able use it in DIFFERENT session.
    response = requests.patch(f"{base_url2}/booking/{item_number}",json=partly_updated_data, headers=headers)
    print(f"Status code for PATCH operation:{res_code(response.status_code)}\n")
    time.sleep(5)


@pytest.mark.order(4)
@pytest.mark.komple
def test_delete(auth, cache, res_code):# We will delete the created item and receive code 201
    headers = {
    "Content-Type": "application/json",
    "Cookie": f"token={auth}"
    }
    item_number = cache.get("item_no",None)#We retrive item number in a cache memory to be able use it in DIFFERENT session.
    response = requests.delete(f"{base_url2}/booking/{item_number}", headers=headers)
    print(f"Status code for DELETE operation:{res_code(response.status_code)}\n")
    
# changes for tring git merge command

#commit in branch b1 to see merge option
#new commit for branch container