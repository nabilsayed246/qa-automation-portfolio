import json
from qa_functions import check_test_status,check_test_duration,check_automation
try: 
    with open("json1.json", "r") as file:
     data = json.load(file)

except FileNotFoundError:
    print("JSON file not found")
    exit()
except json.JSONDecodeError:
    print("Invalid JSON format")
    exit()


print("Test name:",data["test_name"])
print("Status:",data["status"])
print("Duration:",data["duration"],"seconds")

fast_test=check_test_duration(data)
#fast_test=data["duration"]<3
#test_passed=data["status"]=="PASS"and data["error"] is None
test_passed=check_test_status(data)
print("Duration check:", fast_test)
automation_test=check_automation(data)
print("Automation check: ",automation_test)
overall_success=fast_test and test_passed
if overall_success:
    print("FINAL RESULT: PASS")
else:
    print("FINAL RESULT: FAIL")
#print("Overall result", overall_success)
