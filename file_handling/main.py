#import req modules
import json

#Create data
test_cases={
    "id":"TC_001",
    "Title":"Verify login success",
    "Preconditions":"chrome browser",
    "Steps":"open url and click on login page and insert data then check",
    "Expected result":"Login success"
}

#store the data in json file
with open("test.json","w") as f:
    json.dump(test_cases,f,indent="")

print("Data saved!")

#load the data from the file
with open("test.json","r") as f:
    loaded_data=json.load(f)

#display all the data
print("ID: ", loaded_data["id"])
print("Title: ",loaded_data["Title"])