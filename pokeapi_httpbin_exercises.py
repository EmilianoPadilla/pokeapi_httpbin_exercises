
import requests

base_url = "https://pokeapi.co/api/v2/pokemon/"

while True:
    name = input("Give me the name of a pokemon: ")
    poke_info = requests.get(f"{base_url}{name}")

    if poke_info.status_code == 200:
        data = poke_info.json()

        print(f"Nombre: {data['name'].capitalize()}") 
        print(f"ID: {data["id"]}")
     
        for line in data["types"]:
            type_name = line["type"]["name"]
            print(f"Type: {type_name}")

        altura_en_cm = data["height"] * 10 
        print(f"Altura: {altura_en_cm} cm") 

        peso_en_kg = int(data["weight"] / 10) 
        print(f"Peso: {peso_en_kg} kg")
        break
        
    else: 
        print(f"Ese pokemon no existe. Error {poke_info.status_code}")


print("\n")

# payload = {"page": 2, "count": 25}   *This are arguments, but they can also be on the ulr like below

head = {                   #This are headers and are added like below
    "X-Test": "HelloWorld",
    "Username": "Emiliano"
}
bin_get = requests.get("https://httpbin.org/get?name=Mateo&age=15" , headers = head)

print(bin_get.text)


print("-"*120)

info = {                           #this is how to post with data
    "username": "Mateo",
    "password": "123"
}
bin_post = requests.post("https://httpbin.org/post" , json = info)

print(f"JSON: {bin_post.json()["json"]}")

print("-"*120)

print(bin_post.headers)             #This helps to check if you should use JSON or Data

