import os
import time
import signal
import argparse
import subprocess
import pygame

from utils.utils import *
from dashboards.PS2SMB.constants import *
from dashboards.PS2SMB.SMB import *

'''
A dashboard to be displayed on the displayHATmini for running a PS2 SMB server for Open PS2 Loader. Needs sudo permissions to manange the server status.
See the README.md for setup.
'''

parser = argparse.ArgumentParser()
parser.add_argument(
    "--debug",
    action="store_true",
    help="Enable debug mode"
)

args = parser.parse_args()

if args.debug:
    print("Debug ON.")
else:
    print("Debug OFF.")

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

pygame.font.init()
#these font paths need to specified (can't use sysfonts), or else the wrong fonts can be loaded during auto startup
DEFAULT_FONT = pygame.font.Font(FONT_PATH, 17)
INSTRUCTIONS_FONT = pygame.font.Font(FONT_PATH, 13)

TITLE_POSITION = pygame.Rect(LOGO_DIMENSIONS[0] + LOGO_PADDING, 0, WIDTH, HEIGHT // 7)
ADDRESS_POSITION = pygame.Rect(LOGO_DIMENSIONS[0] + LOGO_PADDING, HEIGHT // 7, WIDTH, HEIGHT // 7)
SUBNET_POSITION = pygame.Rect(0, HEIGHT * 2 // 7, WIDTH, HEIGHT // 7)
GATEWAY_POSITION = pygame.Rect(0, HEIGHT * 3 // 7, WIDTH, HEIGHT // 7)
SHARE_POSITION = pygame.Rect(0, HEIGHT * 4 // 7, WIDTH, HEIGHT // 7)
INSTRUCTIONS_POSITION = pygame.Rect(0, HEIGHT * 5 // 7, WIDTH, HEIGHT // 7)
CALENDAR_POSITION = pygame.Rect(0, HEIGHT * 6 // 7, WIDTH, HEIGHT // 7)

smb_status = "Error."
brightness = 1.0
clock = pygame.time.Clock()

def restart_smb() -> str:
    '''
    Attempts a subprocess to restart the smbd service with sudo permissions. If successful, sets the LED to GREEN and returns "Running!", else turns the LED off
    and returns "Error."
    '''
    try:
        subprocess.run(["sudo", "systemctl", "restart", "smbd"], check=True)
        display_hat.set_led(r=0.0, g=0.5, b=0.0)
        return "Running!"
    except:
        display_hat.set_led(r=0.0, g=0.0, b=0.0)  
        return "Error."
    
def disable_smb() -> str:
    '''
    Attempts a subprocess to stop the smbd service with sudo permissions. If successful, sets the LED to RED and returns "Stopped.", else turns the LED off
    and returns "Error."
    '''
    try:
        subprocess.run(["sudo", "systemctl", "stop", "smbd"], check=True)
        display_hat.set_led(r=0.5, g=0.0, b=0.0)
        return "Stopped."
    except:
        display_hat.set_led(r=0.0, g=0.0, b=0.0)
        return "Error."

if not args.debug:
    smb_status = restart_smb() #attempt to start the service before displaying anything

screen.fill(BACKGROUND_COLOUR)

#most of the information right now is static, so we can get away with drawing it once
logo = pygame.image.load(LOGO_PATH).convert_alpha()
logo.set_colorkey(BACKGROUND_COLOUR)
screen.blit(logo, LOGO_COORDINATES)

address_rect = pygame.draw.rect(screen, BACKGROUND_COLOUR, ADDRESS_POSITION)
draw_text_to_screen(screen, DEFAULT_FONT, "IP: " + SMB_IP_ADDRESS + " Port: " + PORT, TEXT_COLOUR, get_coordinates_for_text(address_rect))

subnet_rect = pygame.draw.rect(screen, BACKGROUND_COLOUR, SUBNET_POSITION)
draw_text_to_screen(screen, DEFAULT_FONT, "Subnet Mask: " + SUBNET_MASK, TEXT_COLOUR, get_coordinates_for_text(subnet_rect))

gateway_rect = pygame.draw.rect(screen, BACKGROUND_COLOUR, GATEWAY_POSITION)
draw_text_to_screen(screen, DEFAULT_FONT, "Default Gateway: " + DEFAULT_GATEWAY, TEXT_COLOUR, get_coordinates_for_text(gateway_rect))

share_rect = pygame.draw.rect(screen, BACKGROUND_COLOUR, SHARE_POSITION)
draw_text_to_screen(screen, DEFAULT_FONT, "Share: " + SHARE_NAME + " | User: " + USERNAME, TEXT_COLOUR, get_coordinates_for_text(share_rect))

for idx, colour in enumerate(PLAYSTATION_COLOURS):
    #additional formatting/colours for the commands
    padding_fix = (idx % 2) * - 3
    INSTRUCTIONS_POSITION = pygame.Rect((WIDTH * idx // 4) + padding_fix, HEIGHT * 5 // 7, WIDTH // 4, HEIGHT // 7)
    instructions_rect = pygame.draw.rect(screen, BACKGROUND_COLOUR, INSTRUCTIONS_POSITION)
    draw_text_to_screen(screen, INSTRUCTIONS_FONT, INSTRUCTIONS[idx], PLAYSTATION_COLOURS[idx], get_coordinates_for_text(instructions_rect))

ms_since_last_update = 0
while running:
    ms_since_last_update += clock.tick(60) #get input at 60fps but only update the display at 1fps to use less resources

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    #get button input
    if not args.debug:
        if display_hat.read_button(display_hat.BUTTON_A): #pressing A toggles display on/off
            if brightness:
                brightness = 0.0
                display_hat.set_led(r=0.0, g=0.0, b=0.0)
            else:
                brightness = 1.0
                display_hat.set_led(*STATUS_LED_COLOURS[smb_status])
            display_hat.set_backlight(brightness)
            time.sleep(0.25)

        if display_hat.read_button(display_hat.BUTTON_B): #pressing B shuts down device (i don't have a power button)
            subprocess.run(["sudo", "shutdown", "-P", "now"], check=False)
            running = False
            continue

        if display_hat.read_button(display_hat.BUTTON_X): #pressing X restarts the smbd service
            smb_status = restart_smb()
            time.sleep(0.25)

        if display_hat.read_button(display_hat.BUTTON_Y): #pressing Y stops the smbd service
            smb_status = disable_smb()
            time.sleep(0.25)

    if not brightness:
        continue

    if ms_since_last_update >= UPDATE_INTERVAL: #added this for less load to the pi's CPU, only update once every second
        #only need to update the status and time currently, everything else right now is static
        title_rect = pygame.draw.rect(screen, BACKGROUND_COLOUR, TITLE_POSITION)
        draw_text_to_screen(screen, DEFAULT_FONT, "SMB Server Status: " + smb_status, STATUS_COLOURS[smb_status], get_coordinates_for_text(title_rect))

        calendar_rect = pygame.draw.rect(screen, BACKGROUND_COLOUR, CALENDAR_POSITION)
        draw_text_to_screen(screen, DEFAULT_FONT, get_date() + " | " + get_time(), TEXT_COLOUR, get_coordinates_for_text(CALENDAR_POSITION))

        if not args.debug:
            update_display(display_hat, screen)
        else:
            pygame.display.flip()
        ms_since_last_update = 0
pygame.quit()