dict1={"apple":100,"banana":200,"mango":30}
dict2={"apple":200,"banana":30,"oarange":60}
result=dict1.copy()
for key,value in dict2.items():
    if key in result:
        result[key]=result[key]+value
    else:
        result[key]=value
print("merged dictionary:",result)