NEWS_SCROLL_SPEED = 3
HEADLINE_GAP = 12

TEXT_COLOUR = (255, 255, 255)
CALENDAR_BACKGROUND_COLOUR = (0, 100, 0)
WEATHER_BACKGROUND_COLOUR = (0, 0, 255)
INSTRUCTIONS_BACKGROUND_COLOUR = (0, 0, 0)
NEWS_BACKGROUND_COLOUR = (255, 0, 0)
EMOJI_DIMENSIONS = (40, 40)
EMOJI_PADDING = 5

INSTRUCTIONS = ["A = Toggle display on/off", "B = Exit dashboard", "X = Refresh weather",  "Y = Pause/resume camera"]

WMO_WEATHER_CODES = { #codes from https://open-meteo.com/en/docs
    0: "Clear sky",
    1: "Mainly clear",
    2: "Partly cloudy",
    3: "Overcast",
    45: "Fog",
    48: "Rime fog",
    51: "Light drizzle",
    53: "Moderate drizzle",
    55: "Dense drizzle",
    56: "L. Freeze drizzle",
    57: "H. Freeze drizzle",
    61: "Light rain",
    63: "Moderate rain",
    65: "Heavy rain",
    66: "L. Freezing rain",
    67: "H. Freezing rain",
    71: "Slight snow fall",
    73: "Medium snow fall",
    75: "Heavy snow fall",
    77: "Snow grains",
    80: "Slight rainshower",
    81: "Rain showers",
    82: "Heavy rainshower",
    85: "Slight snowshower",
    86: "Heavy snowshower",
    95: "Thunderstorm",
    96: "L. Hail/Thunder",
    99: "H. Hail/Thunder"
}

WMO_WEATHER_EMOJI_PATHS = { #codes from https://open-meteo.com/en/docs, img from Twemoji: https://github.com/twitter/twemoji
    0: "./dashboards/daily_news/img/sun.png",
    1: "./dashboards/daily_news/img/sun_small_cloud.png",
    2: "./dashboards/daily_news/img/sun_cloud.png",
    3: "./dashboards/daily_news/img/cloud.png",
    45: "./dashboards/daily_news/img/fog.png",
    48: "./dashboards/daily_news/img/fog.png",
    51: "./dashboards/daily_news/img/rain_cloud.png",
    53: "./dashboards/daily_news/img/rain_cloud.png",
    55: "./dashboards/daily_news/img/rain_cloud.png",
    56: "./dashboards/daily_news/img/rain_cloud.png",
    57: "./dashboards/daily_news/img/rain_cloud.png",
    61: "./dashboards/daily_news/img/rain_cloud.png",
    63: "./dashboards/daily_news/img/rain_cloud.png",
    65: "./dashboards/daily_news/img/rain_cloud.png",
    66: "./dashboards/daily_news/img/rain_cloud.png",
    67: "./dashboards/daily_news/img/rain_cloud.png",
    71: "./dashboards/daily_news/img/snowflake.png",
    73: "./dashboards/daily_news/img/snowflake.png",
    75: "./dashboards/daily_news/img/snowflake.png",
    77: "./dashboards/daily_news/img/snowflake.png",
    80: "./dashboards/daily_news/img/rain_cloud.png",
    81: "./dashboards/daily_news/img/rain_cloud.png",
    82: "./dashboards/daily_news/img/rain_cloud.png",
    85: "./dashboards/daily_news/img/snowflake.png",
    86: "./dashboards/daily_news/img/snowflake.png",
    95: "./dashboards/daily_news/img/lightning_rain.png",
    96: "./dashboards/daily_news/img/lightning_rain.png",
    99: "./dashboards/daily_news/img/lightning_rain.png"
}