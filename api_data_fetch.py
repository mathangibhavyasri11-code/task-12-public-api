# Q2. Install and import the requests library.
import requests
import json

# Q3. Use a free public API (JSONPlaceholder API).
url = "https://jsonplaceholder.typicode.com/users/1"

# Q4. Send GET request and inspect response status code.
try:
    response = requests.get(url)
    print("Status Code:", response.status_code)

    # Q5. Parse JSON response into Python dictionary.
    if response.status_code == 200:
        data = response.json()

        # Q6. Extract required fields from JSON.
        name = data["name"]
        email = data["email"]
        city = data["address"]["city"]

        # Q8. Format and display clean output.
        print("=== User Details ===")
        print("Name:", name)
        print("Email:", email)
        print("City:", city)

        # Q9. Store fetched data in a local file.
        with open("api_output.txt", "w") as file:
            file.write(f"Name: {name}\n")
            file.write(f"Email: {email}\n")
            file.write(f"City: {city}\n")

    else:
        print("Failed to fetch data from API.")

# Q7. Handle API errors gracefully.
except requests.exceptions.RequestException as e:
    print("API Request Error:", e)
