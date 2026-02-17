RSS_URL = "https://toronto.citynews.ca/feed/"
WEATHER_API_URL = "https://api.open-meteo.com/v1/forecast?latitude=43&longitude=-79&current_weather=true"
CAMERA_API_URL = "https://511on.ca/api/v2/get/cameras"

API_INTERVALS = {"cameras": 3600,
                "camera_change": 10,
                "weather": 1800,
                "news": 3600} #seconds
MAX_REQUEST_TIME = 5 #seconds