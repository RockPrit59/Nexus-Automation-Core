import os
import requests

os.makedirs("assets", exist_ok=True)

# Downloading a beautiful, dark futuristic tech background from Unsplash
bg_url = "https://images.unsplash.com/photo-1518770660439-4636190af475?q=80&w=1200&auto=format&fit=crop"

print("📥 Downloading Futuristic Background...")
with open("assets/bg.jpg", 'wb') as f:
    f.write(requests.get(bg_url).content)
print("✅ Background downloaded successfully to 'assets/bg.jpg'!")