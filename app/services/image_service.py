import urllib.parse
from app.core.config import settings

class ImageService:
    def generate_image_url(self, keywords: list) -> str:
        """
        Generates a Pollinations.ai image URL based on keywords.
        """
        prompt = ", ".join(keywords)
        # Use configurable style from settings
        styled_prompt = f"{prompt}, {settings.IMAGE_STYLE}"
        
        encoded_prompt = urllib.parse.quote(styled_prompt)
        url = f"{settings.POLLINATIONS_BASE_URL}{encoded_prompt}?width={settings.IMAGE_WIDTH}&height={settings.IMAGE_HEIGHT}&nologo=true&model={settings.POLLINATIONS_MODEL}"
        
        # If an API key is provided, append it to the URL
        # Note: Depending on the Pollinations version, they might use the 'key' param or headers.
        # Adding it as a parameter 'seed' is common, but here we add it as 'auth' or similar if they require it.
        if settings.POLLINATIONS_API_KEY:
            url += f"&key={settings.POLLINATIONS_API_KEY}"
            
        return url

image_service = ImageService()
