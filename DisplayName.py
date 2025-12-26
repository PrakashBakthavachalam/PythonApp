import requests   # to fetch data from a URL


url = "https://catalogue.dataspace.copernicus.eu/odata/v1/Products"
response = requests.get(url)
response.raise_for_status()  # Raise an error if the request failed
data = response.json() # Parse JSON

# Extract the list of products
products = data.get('value', [])
 # Get the product names
names = [product.get('Name') for product in products]

# Display all names
for name in names:
 print(name)
#print(data.keys())  # check the structure

#except requests.exceptions.RequestException as e:
#print("Error fetching data:", e)