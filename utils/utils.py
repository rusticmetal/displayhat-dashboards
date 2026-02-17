import pygame
import datetime

FONT_PATH = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

def draw_text_to_screen(screen: pygame.Surface, font: pygame.font.Font, text: str, colour: tuple[int, int, int],
                center: tuple[int, int]) -> None:
    '''
    Creates a surface for the given text with the selected font and colours, and blits it to the screen using
    center's coordinates.
    '''
    text_surface = font.render(text, True, colour)
    text_rect = text_surface.get_rect()
    text_rect.center = center
    screen.blit(text_surface, text_rect)

def get_coordinates_for_text(rect: pygame.rect.Rect, row_index:int =1, rows:int =2, column_index:int =1, columns:int =2) -> tuple[int, int]:
    '''
    Slices rect into a grid based on the number of rows and columns, and returns the coordinates based on that grid according to row_index and column_index where text
    will be placed. By default, gives the center of rect. 1 <= row_index < rows and 1 <= column_index < columns.
    '''
    return (rect.x + (rect.width * column_index// columns), rect.y + (rect.height * row_index // rows))
        
def get_day() -> str:
    return datetime.datetime.today().strftime("%A")

def get_date() -> str:
    return datetime.date.today().strftime("%B %d, %Y")

def get_time() -> str:
    return datetime.datetime.now().strftime("%I:%M:%S %p")