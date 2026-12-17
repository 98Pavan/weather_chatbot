# import requests
# print('my environment is ready ')
# print('request_version',requests.__version__)

def add(a, b):
    return a + b

TOOLS = {"add": add}          # name -> real function
args = {"a": 2, "b": 3}       # the inputs the boss chose

result = TOOLS["add"](**args)
print(result)                  # 5
