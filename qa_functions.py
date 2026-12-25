
def check_test_status (data):
    return data["status"]=="PASS"and data.get("error") is None
    
def check_test_duration(data):
    return data["duration"]<3

def check_automation(data):
    return data["automated"] is True 

def login(username,password):
    if username=="admin" and password =="pass123":
        return True
    else:
        return False