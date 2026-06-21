import requests
import json

def fetch_data():
    url = "https://fakestoreapi.com/products"

    response = requests.get(url)

    if response.status_code != 200:
        print("Error fetching data")
        return
    
    data = response.json()

    with open("product_data.json", "w") as file:
        json.dump(data, file, indent=4)

    return data


if __name__ == "__main__":
    fetch_data()



