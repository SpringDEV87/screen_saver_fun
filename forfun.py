import pygame
import random
import sys
import os
import ctypes

# Initialize pygame
pygame.init()

# Your exact screen configuration
SCREEN1_WIDTH = 1920
SCREEN1_HEIGHT = 1080
SCREEN2_WIDTH = 1920  
SCREEN2_HEIGHT = 1080

TOTAL_WIDTH = SCREEN1_WIDTH + SCREEN2_WIDTH  # 3840 pixels wide
TOTAL_HEIGHT = 1080  # Both screens are 1080 high

print(f"Creating Matrix rain across both screens: {TOTAL_WIDTH}x{TOTAL_HEIGHT}")

# Create window spanning both screens
os.environ['SDL_VIDEO_WINDOW_POS'] = "0,0"
screen = pygame.display.set_mode((TOTAL_WIDTH, TOTAL_HEIGHT), pygame.NOFRAME)
pygame.display.set_caption("Matrix Digital Rain - Dual Screen")

# Colors
BLACK = (0, 0, 0)
GREEN = (0, 255, 0)
BRIGHT_GREEN = (180, 255, 180)

# Font
font_size = 20
font = pygame.font.SysFont('couriernew', font_size, bold=True)

# Rain drops class
class RainDrop:
    def __init__(self, total_width):
        self.total_width = total_width
        self.column = random.randint(0, total_width // font_size)
        self.speed = random.randint(5, 15)
        self.length = random.randint(5, 30)
        self.chars = []
        self.y_positions = []
        self.reset()
        
    def reset(self):
        self.y = random.randint(-100, -10)
        self.chars = [self.random_char() for _ in range(self.length)]
        self.y_positions = [self.y + i * font_size for i in range(self.length)]
        
    def random_char(self):
        chars = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"
        chars += "ΑΒΓΔΕΖΗΘΙΚΛΜΝΞΟΠΡΣΤΥΦΧΨΩαβγδεζηθικλμνξοπρστυφχψω"
        chars += "ｦｧｨｩｪｫｬｭｮｯｰｱｲｳｴｵｶｷｸｹｺｻｼｽｾｿﾀﾁﾂﾃﾄﾅﾆﾇﾈﾉﾊﾋﾌﾍﾎﾏﾐﾑﾒﾓﾔﾕﾖﾗﾘﾙﾚﾛﾜﾝ"
        return random.choice(chars)
    
    def update(self):
        # Move the drop
        self.y += self.speed
        
        # Update positions for each character
        for i in range(self.length):
            self.y_positions[i] = self.y + i * font_size
            
        # Randomly change some characters
        for i in range(self.length):
            if random.random() < 0.05:  # 5% chance to change a character
                self.chars[i] = self.random_char()
                
        # Reset if drop goes off screen
        if self.y - self.length * font_size > TOTAL_HEIGHT:
            self.reset()
    
    def draw(self, surface):
        for i, (char, y_pos) in enumerate(zip(self.chars, self.y_positions)):
            # Fade effect - brighter at the head, darker at the tail
            if i == 0:
                color = BRIGHT_GREEN
            else:
                # Calculate brightness based on position in the drop
                brightness = 255 - (i * 255 // self.length)
                color = (0, brightness, 0)
                
            # Only draw if on screen
            if 0 <= y_pos < TOTAL_HEIGHT:
                text = font.render(char, True, color)
                surface.blit(text, (self.column * font_size, y_pos))

# Create rain drops spanning both screens
# Total width is 3840 pixels, with font size 20 = 192 columns
num_drops = TOTAL_WIDTH // font_size
drops = [RainDrop(TOTAL_WIDTH) for _ in range(num_drops)]

print(f"Created {num_drops} rain drops spanning both 1920x1080 screens")

# Main loop
clock = pygame.time.Clock()
running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                running = False
                #clock screen if user press ESC
                ctypes.windll.user32.LockWorkStation() # WIN DOWN + L
    
    # Fill screen with black
    screen.fill(BLACK)
    
    # Update and draw drops across both screens
    for drop in drops:
        drop.update()
        drop.draw(screen)
    
    # Update display
    pygame.display.flip()
    
    # Cap at 30 FPS
    clock.tick(30)

# Quit pygame
pygame.quit()
sys.exit()