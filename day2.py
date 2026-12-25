def calculate_average(x,y,z):
    return (x+y+z)/3
   
def count_results (results):
    passed=0
    failed=0

    for result in results:
        if result=="PASS":
            passed+=1
        else:
            failed+=1 
    return passed, failed     

def assess_quality(pass_rate):
    if pass_rate>=90:
        assess="Excellent"
    elif pass_rate>70:
        assess="Good"
    else:
        assess="Needs Improvement"
    return assess            
test_results=[]
total=len(test_results)

passed,failed=count_results(test_results)

print("PASSED",passed)
print("FAILED",failed)
print("Total", total)
if total==0:
    print("ERROR: No tests were executed")
else:
    passrate=passed*100/total
    print("Pass rate",passrate)
    print("assess quality is",assess_quality(passrate))
#print(assess_quality(95))
#print(assess_quality(80))
#rint(assess_quality(60))
