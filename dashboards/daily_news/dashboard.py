import os
import time
import random
import signal
import argparse
from io import BytesIO

import pygame
import feedparser
import requests

from utils.utils import *
from dashboards.daily_news.constants import *
from dashboards.daily_news.API import *

'''
A dashboard to be displayed on the displayHATmini. Currently displays the date, weather information, traffic cameras, and an RSS newsfeed, all local to Toronto.

Run this with python dashboard.py --debug' to run it on a computer. Use --offline to run without querying any APIs.

Replace the URLs in constants.py with relevant ones to your location if you want. The camera implementation will likely not work with other APIs, so it requires tweaking.
'''

parser = argparse.ArgumentParser()
parser.add_argument(
    "--debug",
    action="store_true",
    help="Enable debug mode"
)

parser.add_argument(
    "--offline",
    action="store_true",
    help="Turn off api calls"
)
args = parser.parse_args()

if args.debug:
    print("Debug ON.")
else:
    print("Debug OFF.")

if args.offline:
    print("API calls disabled.")
else:
    print("API calls enabled.")

#display setup
if not args.debug:
    from displayhatmini import DisplayHATMini
    from utils.displayhat_utils import *
    display_hat = DisplayHATMini(None)
    os.putenv('SDL_VIDEODRIVER', 'dummy')
    pygame.display.init()
    screen = pygame.Surface((display_hat.WIDTH, display_hat.HEIGHT))
    WIDTH = display_hat.WIDTH
    HEIGHT = display_hat.HEIGHT
    pygame.display.set_mode((WIDTH, HEIGHT))
else: #this is for rendering on a computer environment instead of the display HAT
    pygame.display.init()
    WIDTH = 320
    HEIGHT = 240
    screen = pygame.display.set_mode((WIDTH, HEIGHT))

running = True
def _exit(sig, frame):
    global running
    running = False
signal.signal(signal.SIGINT, _exit)

#sections for each type of information
CALENDAR_POSITION = pygame.Rect(0, 0, WIDTH // 2, HEIGHT // 2)
WEATHER_POSITION = pygame.Rect(WIDTH // 2, 0, WIDTH // 2, HEIGHT // 3)
INSTRUCTIONS_POSITION = pygame.Rect(0, HEIGHT // 2, WIDTH // 2, HEIGHT - (HEIGHT // 2) - (HEIGHT // 5))
CAMERA_IMAGE_POSITION = (WIDTH // 2, HEIGHT // 3)
IMAGE_DIMENSIONS = (WIDTH // 2, HEIGHT - (HEIGHT // 3) - (HEIGHT // 5))
NEWS_POSITION = pygame.Rect(0, HEIGHT // 5 * 4, WIDTH, HEIGHT // 5)
current_news_text_x_position = NEWS_POSITION.right #starts the scrolling news feed on the right

def get_news_headlines(rss_feed_url: str=RSS_URL) -> str:
    '''
    Returns a string of all the titles parsed from the given rss feed url, separated by a series of spaces.
    Returns an empty string if there was an error or timeout parsing the rss feed.
    '''
    if args.offline:
        return "News Title Placeholder!"
    
    try:
        feed = feedparser.parse(rss_feed_url)
        news_text = ""
        for entry in feed.entries:
            entry_title = entry.get("title")
            news_text += f"{entry_title} "
            news_text += " "*HEADLINE_GAP
        api_timers["news"] = time.time()
        print("Updated news!")
        return news_text
    except Exception as e:
        print("Error with getting news headlines: "  + str(e))
        return ""

def get_api_data(url: str, data_type: str) -> dict[str, any]:
    '''
    Sends a request to url and returns a dictionary corresponding to the json data of the response.
    Returns an empty dictionary if the request did not complete or had a non-200 status code.
    Updates the api timer corresponding to the type of data, e.x. "weather" or "cameras"
    '''
    if args.offline:
        return {}
    try:
        response = requests.get(url, timeout=MAX_REQUEST_TIME)
        if response.status_code == 200:
            data = response.json()
            api_timers[data_type] = time.time()
            print("Updated " + data_type + " data!")
            return data
        else:
            print("Could not retrieve " + data_type + " data, status code: " + str(response.status_code))
            return {}
    except Exception as e:
        print("Error getting " + data_type + " data: " + str(e))
        return {}

def get_random_camera_feed() -> str:
    '''
    Chooses a random camera feed from the enabled cameras from within the camera data (if one can be found within MAX_RETRIES), and returns its url.
    Returns a blank string if no camera could be found.
    '''
    MAX_RETRIES = 5
    retries = 0
    while retries < MAX_RETRIES:
        try:
            camera = random.choice(camera_data)
            view = random.choice(camera['Views'])
            if view['Status'] == 'Enabled':
                return view['Url']
            else:
                print("Camera not enabled.")
        except:
            return ""
        retries += 1
    return ""

def load_image_from_url(image_url) -> pygame.Surface| None:
    '''
    Returns a pygame surface containing the image if one exists at the url. Returns None if there is an error
    '''
    if image_url:
        try:
            response = requests.get(image_url, timeout=MAX_REQUEST_TIME)
            image_bytes = BytesIO(response.content)
            image = pygame.image.load(image_bytes)
            image = pygame.transform.scale(image, IMAGE_DIMENSIONS)
            return image
        except:
            return None
        
def load_emoji(path):
    try:
        return pygame.image.load(path).convert_alpha()
    except Exception as e:
        print(f"Failed to load {path}: {e}")
        return None
        
clock = pygame.time.Clock()
pygame.font.init()
font = pygame.font.Font(FONT_PATH, 18)
instructions_font = pygame.font.Font(FONT_PATH, 13)
brightness = 1.0

api_timers = {}
for api_name, interval in API_INTERVALS.items():
    api_timers[api_name] = time.time() - interval
weather_data = {}
camera_data = {}
current_news_headlines = ""
camera_paused = False

weather_emojis = {}
for weather_code, path in WMO_WEATHER_EMOJI_PATHS.items():
    weather_emojis[weather_code] = load_emoji(path)

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    #get button input
    if not args.debug:
        if display_hat.read_button(display_hat.BUTTON_A):
            if brightness:
                brightness = 0.0
            else:
                brightness = 1.0
            display_hat.set_backlight(brightness)
            time.sleep(0.25)
        if display_hat.read_button(display_hat.BUTTON_B):
            display_hat.set_backlight(0.0)
            running = False
        if display_hat.read_button(display_hat.BUTTON_X):
            weather_data = get_api_data(WEATHER_API_URL, "weather")
            time.sleep(0.25)
        if display_hat.read_button(display_hat.BUTTON_Y):
            camera_paused = not camera_paused
            time.sleep(0.25)

    if not brightness:
        continue

    screen.fill((0, 0, 0))

    #date and time
    calendar_rect = pygame.draw.rect(screen, CALENDAR_BACKGROUND_COLOUR, CALENDAR_POSITION)
    draw_text_to_screen(screen, font, get_day(), TEXT_COLOUR, get_coordinates_for_text(CALENDAR_POSITION, 1, 4, 1, 2))
    draw_text_to_screen(screen, font, get_time(), TEXT_COLOUR, get_coordinates_for_text(CALENDAR_POSITION, 2, 4, 1, 2))
    draw_text_to_screen(screen, font, get_date(), TEXT_COLOUR, get_coordinates_for_text(CALENDAR_POSITION, 3, 4, 1, 2))

    #weather
    weather_rect = pygame.draw.rect(screen, WEATHER_BACKGROUND_COLOUR, WEATHER_POSITION)
    if time.time() - api_timers["weather"] >= API_INTERVALS["weather"]:
        weather_data = get_api_data(WEATHER_API_URL, "weather")
    try:
        current_temp = str(weather_data['current_weather']['temperature']) + str(weather_data['current_weather_units']['temperature'])
        weather_type = WMO_WEATHER_CODES[weather_data['current_weather']['weathercode']]
        draw_text_to_screen(screen, font, current_temp, TEXT_COLOUR, get_coordinates_for_text(WEATHER_POSITION, 1, 3))
        draw_text_to_screen(screen, font, weather_type, TEXT_COLOUR, get_coordinates_for_text(WEATHER_POSITION, 2, 3))
        img = weather_emojis.get(weather_data['current_weather']['weathercode'])
        
        if img:
            scaled_image = pygame.transform.scale(img, EMOJI_DIMENSIONS)
            screen.blit(scaled_image, (WIDTH - EMOJI_DIMENSIONS[0] - EMOJI_PADDING, EMOJI_PADDING))
    except:
        draw_text_to_screen(screen, font, "Weather Error", TEXT_COLOUR, get_coordinates_for_text(WEATHER_POSITION))

    #instructions
    for index, instruction in enumerate(INSTRUCTIONS):
        draw_text_to_screen(screen, instructions_font, instruction, TEXT_COLOUR, get_coordinates_for_text(INSTRUCTIONS_POSITION, index + 1, len(INSTRUCTIONS) + 1))

    #traffic cameras
    if time.time() - api_timers["cameras"] >= API_INTERVALS["cameras"]:
        camera_data = get_api_data(CAMERA_API_URL, "cameras")

    if time.time() - api_timers["camera_change"] >= API_INTERVALS["camera_change"] and not camera_paused:
        camera_image_url = get_random_camera_feed()
        image = load_image_from_url(camera_image_url)
        api_timers["camera_change"] = time.time()
    if image:
        screen.blit(image, CAMERA_IMAGE_POSITION)

    #news
    pygame.draw.rect(screen, NEWS_BACKGROUND_COLOUR, NEWS_POSITION)
    if time.time() - api_timers["news"] >= API_INTERVALS["news"]:
        current_news_headlines = get_news_headlines()
    news_text_surface = font.render(current_news_headlines, True, (255, 255, 255))
    screen.blit(news_text_surface, (current_news_text_x_position, NEWS_POSITION.y + (NEWS_POSITION.height - news_text_surface.get_height()) // 2))

    current_news_text_x_position -= NEWS_SCROLL_SPEED
    if current_news_text_x_position < -news_text_surface.get_width():
        current_news_text_x_position = NEWS_POSITION.right
            
    if not args.debug:
        update_display(display_hat, screen)
    else:
        pygame.display.flip()
    clock.tick(60)
pygame.quit()