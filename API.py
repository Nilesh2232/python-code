import requests
url='https://fakestoreapi.com/products/1'

# ! get() :-fetch data from url
# reponse=requests.get(url)
# data=reponse.json()
# print(data)

# ! post() :-insert data into url
# new_product = {
#     "title": "New Shirt",
#     "price": 500,
#     "description": "Cotton shirt",
#     "image": "https://i.pravatar.cc",
#     "category": "clothing"
# }
# response = requests.post(url, json=new_product)
# print("Status Code:", response.status_code)
# print("Raw Response:", response.text)

# ! put() :-update whole data

# updated_product = {
#     "title": "Updated Shirt",
#     "price": 700,
#     "description": "Updated description",
#     "image": "https://i.pravatar.cc",
#     "category": "clothing"
# }
# response = requests.put(url, json=updated_product)
# print(response.json())

# ! patch() :- update some field of data
# partial_update = {
#     "price": 999
# }
# response = requests.patch(url, json=partial_update)
# print(response.json())

# ! delete() :- delete data
# response = requests.delete(url)
# print(response.json())