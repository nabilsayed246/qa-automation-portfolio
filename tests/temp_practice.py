def login(username,password):
    if (username==""or password==""):
        print("Username and/or password can't be empty")
        return False
    return username=="admin" and password=="pass123"

print("Case1:",login("admin","pass123"))
print("Case2:",login("admin","wrongpass"))
print("Case3:",login("guest","pass123"))
print("Case4:",login("guest","wrongpass"))
print("Case5:",login("","pass123"))
print("Case6:",login("admin",""))