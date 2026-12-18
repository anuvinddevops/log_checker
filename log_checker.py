errors = 0
with open("app.log") as f:
    for line in f:
        if "ERROR" in line:
           errors = errors + 1
print (errors)
