import pygame
from displayhatmini import DisplayHATMini

#this needs to be its own file because just importing the displayhatmini module without being on a raspberry pi (for local debugging) throws a runtime error

def update_display(display_hat: DisplayHATMini, screen: pygame.Surface):
    '''
    Updates the display HAT with the current pygame screen.
    Written by https://github.com/pimoroni.
    '''
    display_hat.st7789.set_window()
    # Grab the pygame screen as a bytes object
    pixelbytes = pygame.transform.rotate(screen, 180).convert(16, 0).get_buffer()
    # Lazy (slow) byteswap:
    pixelbytes = bytearray(pixelbytes)
    pixelbytes[0::2], pixelbytes[1::2] = pixelbytes[1::2], pixelbytes[0::2]
    # Bypass the ST7789 PIL image RGB888->RGB565 conversion
    for i in range(0, len(pixelbytes), 4096):
        display_hat.st7789.data(pixelbytes[i:i + 4096])