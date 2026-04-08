import json
from food_server import fetch_from_api

def main():
    print("--- Claude LLM MCP Configuration (Live Data) ---")
    dish = input("Enter food name for Claude to analyze via MCP: ")
    
    # Live Server Request
    context = fetch_from_api(dish)
    
    if "error" not in context:
        print(f"\n[MCP RESOURCE CONTEXT]:\n{json.dumps(context, indent=2)}")
        print("\n[CLAUDE LLM OUTPUT]:")
        print(f"I've analyzed the {context['dish']} context. It's a classic {context['category']} dish!")
    else:
        print(f"Server Error: {context['error']}")

if __name__ == "__main__":
    main()