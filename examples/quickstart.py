# Example: Quick screenshot
from snapify import Snapify

# Get a free key
client = Snapify.register("demo@example.com")
print(f"API Key: {client.api_key}")

# Screenshot + save
path = client.save("https://example.com", "example.png", full_page=True)
print(f"Saved to: {path}")

# Check usage
print(f"Usage: {client.usage()}")
