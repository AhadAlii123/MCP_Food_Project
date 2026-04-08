import requests

def fetch_from_api(dish_name):
    # API Link: TheMealDB (Open Source)
    url = f"https://www.themealdb.com/api/json/v1/1/search.php?s={dish_name}"
    try:
        # Port 443 (HTTPS) connection to Internet
        response = requests.get(url)
        data = response.json()
        if data['meals']:
            meal = data['meals'][0]
            return {
                "dish": meal['strMeal'],
                "category": meal['strCategory'],
                "recipe": meal['strInstructions'][:300] + "..."
            }
        return {"error": "Dish not found in database"}
    except Exception as e:
        return {"error": str(e)}

if __name__ == "__main__":
    print("MCP Food Server is ready to serve context!")