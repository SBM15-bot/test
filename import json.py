
# import json
# food_ratings = {"organic dog food": 2, "human food": 10}
# json.dumps(food_ratings)
# print(food_ratings)


# person = {
#     "name": "shubham",
#     "hobbies": ["reading", "travelling", "gaming"],
#      "age": 10,
#     "address" : {
#         "city": "dubai",     
#     "state" : "pakistan"
#     } ,
#     "home": ["india", "delhi"]
#    },
# person = {
#     "friends": [
#         {
#             "name": "ghaada",
#             "hobbies": ["eating", "sleeping", "reading"]
#         },
#         {
#             "name": "ghoda",
#             "hobbies": ["running", "swimming"]
#         }
#     ]
# }

# with open("hello_person.json", mode="w", encoding="utf-8") as write_file:
#     json.dump(person, write_file)





import json
json_var = """
{
        "country" : " india", 
        "language_spoken": [
            {
                "names":  ["hindi", "english", "bengali", "telugu"]
                            
                            
            }
        ]
    }
"""
var = json.loads(json_var)
print(var)    
