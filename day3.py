test_result={

"test_id":101,
"test_name":"Login test",
"status":"PASS",
"duration":2.5

}

print("Test name is",test_result["test_name"])
print("Test status is",test_result["status"])

test_result["status"]="FAIL"

test_result["error"]="Invalid credentials"

user={
    
    "name":"Ahmed",
    "email":"ahmed@example.com"    
    }
user["role"]="QA Engineer"
user["email"]="ahmed.qa@example.com"

print("The role is",user["role"])
print("The user's name is",user["name"])
#user["phone"]="01012345678"
if (user.get("phone")) is None:
    print("Phone number not provided")
else:
    print("Phone number is",user.get("phone"))    

test_results=["PASS","FAIL","PASS","PASS","FAIL"]
passed=failed=0
for result in test_results:
    if result=="PASS":passed+=1
    else:failed+=1
    print(result)
print("Passed=",passed,"failed=",failed)
total=passed+failed
if total>0:
    print("Pass rate=",passed*100/total,"%")
else:
    print("No tests were executed")    
   
test_results = [
    {"name": "Login", "status": "PASS"},
    {"name": "Search", "status": "FAIL"},
    {"name": "Checkout", "status": "PASS"},
    {"name": "Logout", "status": "PASS"},
    {"name": "Payment", "status": "FAIL"}
]
passed=failed=0
for result in test_results:
        print("Test name: ",result["name"],"Status:",result["status"])
        if result["status"]=="PASS":passed+=1
        else:failed+=1

print("Paseed:", passed)
print("Failed", failed)

total=passed+failed
if total>0:
    pass_rate=passed*100/total
    print("Pass rate:",pass_rate,"%")
else:
     print("No tests were executed")
