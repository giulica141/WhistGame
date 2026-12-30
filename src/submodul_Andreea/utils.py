# The reusable helper functions for the text 

# This draws the text centered at the the coordinates given
def draw_centered_text(screen, text, font, color, x, y):
    text_surface = font.render(text, True, color)
    # The position of the text using the center 
    text_rect = text_surface.get_rect(center = (x, y))
    screen.blit(text_surface, text_rect)

# This draws the text starting with the top left corner at the given coordinates
def draw_text(screen, text, font, color, x, y):
    text_surface = font.render(text, True, color)
    screen.blit(text_surface, (x, y))