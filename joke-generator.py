"""
Random Joke Generator using External API
Fetches jokes from the JokeAPI service
"""

import requests
import json
from typing import Optional, Dict

class JokeGenerator:
    """Generates random jokes using external API"""
    
    BASE_URL = "https://v2.jokeapi.dev/joke"
    
    def __init__(self):
        """Initialize the Joke Generator"""
        self.session = requests.Session()
    
    def get_random_joke(self, 
                       joke_type: str = "Any",
                       safe_mode: bool = True) -> Optional[Dict]:
        """
        Fetch a random joke from the API
        
        Args:
            joke_type: Type of joke ("Any", "General", "Programming", "Knock-Knock")
            safe_mode: If True, filters out nsfw and religious content
            
        Returns:
            Dictionary containing joke data or None if request fails
        """
        try:
            # Build query parameters
            params = {
                "format": "json"
            }
            
            if safe_mode:
                params["safe-mode"] = "true"
            
            # Make API request
            url = f"{self.BASE_URL}/{joke_type}"
            response = self.session.get(url, params=params, timeout=5)
            response.raise_for_status()
            
            joke_data = response.json()
            
            # Check if the API returned an error
            if joke_data.get("error"):
                print(f"API Error: {joke_data.get('message', 'Unknown error')}")
                return None
            
            return joke_data
        
        except requests.exceptions.RequestException as e:
            print(f"Error fetching joke: {e}")
            return None
    
    def format_joke(self, joke_data: Dict) -> str:
        """
        Format joke data into readable string
        
        Args:
            joke_data: Dictionary containing joke information
            
        Returns:
            Formatted joke string
        """
        if not joke_data:
            return "Failed to fetch joke"
        
        if joke_data.get("type") == "single":
            # Single-line joke
            return joke_data.get("joke", "")
        
        elif joke_data.get("type") == "twopart":
            # Two-part joke (setup and delivery)
            setup = joke_data.get("setup", "")
            delivery = joke_data.get("delivery", "")
            return f"{setup}\n\n{delivery}"
        
        return "Unknown joke format"
    
    def print_random_joke(self, joke_type: str = "Any", safe_mode: bool = True):
        """
        Fetch and print a random joke
        
        Args:
            joke_type: Type of joke to fetch
            safe_mode: If True, filters out inappropriate content
        """
        joke_data = self.get_random_joke(joke_type, safe_mode)
        formatted_joke = self.format_joke(joke_data)
        print(formatted_joke)


def main():
    """Main function to demonstrate joke generator"""
    generator = JokeGenerator()
    
    print("=== Random Joke Generator ===\n")
    
    # Generate a random joke
    print("General Joke:")
    generator.print_random_joke(joke_type="General")
    
    print("\n" + "-" * 40 + "\n")
    
    # Generate a programming joke
    print("Programming Joke:")
    generator.print_random_joke(joke_type="Programming")
    
    print("\n" + "-" * 40 + "\n")
    
    # Generate a knock-knock joke
    print("Knock-Knock Joke:")
    generator.print_random_joke(joke_type="Knock-Knock")


if __name__ == "__main__":
    main()
