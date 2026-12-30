# The configuration for the GUI

# These are the dimensions of the window
# and the target frame rate
WIDTH = 1200
HEIGHT = 800
FPS = 60

# The interface color palette
GREEN = (20, 90, 50)
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GOLD = (200, 170, 90)
LIGHT_GOLD = (230, 200, 120)

# The card dimensions and the image processing settings
CARD_WIDTH = 100
CARD_HEIGHT = 140
CARD_RADIUS = 8
CARD_SIDE_CROP = 2

# The configuration of the fan layout
HAND_FAN_ANGLE = 7 # This is the angle difference between two consecutive cards
HAND_CARD_SPACING = 46 # This is the distance between two consecutive card centers
HAND_CURVATURE = 3 # This is the curvature of the fan

# The additional offsets for the positioning of the hands in the window
HAND_BOTTOM_MARGIN = -10
HAND_TOP_MARGIN = -10
HAND_SIDE_MARGIN = -10

# The central table card layout
TABLE_CARDS_SCALE = 0.7
PLAYED_CARD_HORIZONTAL = 120
PLAYED_CARD_VERTICAL = 115

# The trump card highlight
TRUMP_BORDER_WIDTH = 2
TRUMP_BORDER_PADDING = 4

# The won cards stacks configuration
WON_CARD_SCALE = 0.6
WON_CARD_OFFSET = 3
WON_MAX_VISIBLE_CARDS = 5
WON_LABEL_MARGIN = 15