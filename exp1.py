test_cases = [
    {"userid": "admin", "userPass": "abcd123"},
    {"userid": "TC-01", "userPass": "admin123"},
    {"userid": "admin", "userPass": "admin123"}
]

userId = input("Enter user id: ")
userPass = input("Enter your password: ")

for i in test_cases:
    if userId == i["userid"] and userPass == i["userPass"]:
        print("PASS")
        break
else:
    print("FAIL")
