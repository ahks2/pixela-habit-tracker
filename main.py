import requests
import datetime as dt

#####--------------constants--------------##### :

PIXELA_URL = "https://pixe.la/v1/users"
USER_NAME = " YOUR USERNAME HERE! "
PIXELA_TOKEN = ""
PIXELA_PARAMS ={
    "token" : PIXELA_TOKEN,
    "username" : USER_NAME,
    "agreeTermsOfService" : "yes",
    "notMinor" : "yes"
}
 
#####--------------create a user--------------##### : 

user_creation = requests.post(url=PIXELA_URL,json=PIXELA_PARAMS)
print(user_creation.text)

#####--------------create a graph--------------##### :

GRAPH_URL = f"https://pixe.la/v1/users/{USER_NAME}/graphs"
GRAPH_PARAMS ={
    "id" : " YOUR PIXELA GRAPH ID ",
    "name" : " YOUR PIXELA GRAPH NAME ",
    "unit" : " YOUR PIXELA GRAPH MEASUREMENT ",
    "type" : "float",
    "color" : "shibafu",
}
HEADERS = {
    "X-USER-TOKEN" : PIXELA_TOKEN
}
graph_creation = requests.post(url=GRAPH_URL,json=GRAPH_PARAMS,headers=HEADERS)
print(graph_creation.text)

#####--------------post a pixel--------------##### :

POST_URL = "https://pixe.la/v1/users/testamir/graphs/codegraphforamir"
POST_PARAMS = {
    "date" : dt.datetime.now().strftime("%Y%m%d"),
    "quantity" : input("How many hours have you exercised on your code? ")
}
post_creation = requests.post(url=POST_URL,json=POST_PARAMS,headers=HEADERS)
print(post_creation.text)

#####--------------edit a pixel--------------##### :

CHANGE_DATE = " DATE YOU WANT TO DELETE "
CHANGE_URL = f"https://pixe.la/v1/users/testamir/graphs/codegraphforamir/{CHANGE_DATE}"
CHANGE_PARAMS = {
    "quantity" : "8.5"
}
post_change = requests.put(url=CHANGE_URL,json=CHANGE_PARAMS,headers=HEADERS)
print(post_change.text)

#####--------------delete a pixel--------------##### :

DELETE_DATE = " DATE YOU WANT TO DELETE "
DELETE_URL = f"https://pixe.la/v1/users/testamir/graphs/codegraphforamir/{DELETE_DATE}"

post_delete = requests.delete(url=DELETE_URL,headers=HEADERS)
print(post_delete.text)

#####--------------finish!--------------##### :
