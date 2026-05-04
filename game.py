import pygame
import sys
import os

# --- Game Constants ---
WIDTH, HEIGHT = 800, 600
FPS = 60
FALL_SPEED = 600       # How fast circles fall (pixels per second)
HIT_LINE_Y = 500       # The Y-coordinate of the target line
CIRCLE_RADIUS = 20

# --- Timing Windows (Approximations) ---
# How early/late (in seconds) the user can tap to get different scores
PERFECT_WINDOW = 0.05
GREAT_WINDOW = 0.10
OK_WINDOW = 0.15

# --- Colors ---
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 50, 50)
GREEN = (50, 255, 50)
BLUE = (50, 150, 255)
GOLD = (255, 215, 0)

def load_beatmap(filepath):
    """Reads the float values from the generated txt file."""
    if not os.path.exists(filepath):
        print(f"Error: Could not find {filepath}")
        sys.exit()
        
    with open(filepath, 'r') as f:
        return [float(line.strip()) for line in f.readlines() if line.strip()]

def main():
    # Initialize Pygame and its mixer for audio
    pygame.init()
    pygame.mixer.init()

    # Setup display
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Python Rhythm Game")
    clock = pygame.time.Clock()
    font = pygame.font.SysFont("Arial", 36)
    feedback_font = pygame.font.SysFont("Arial", 48, bold=True)

    # File paths
    audio_file = './0001.mp3'
    beatmap_file = './0001.beatmap.txt'

    # Load audio and beatmap
    try:
        pygame.mixer.music.load(audio_file)
    except pygame.error as e:
        print(f"Error loading audio file: {e}")
        sys.exit()

    active_beats = load_beatmap(beatmap_file)
    score = 0
    combo = 0

    # Variables for visual hit feedback (e.g. "PERFECT!")
    feedback_text = ""
    feedback_color = WHITE
    feedback_timer = 0  # How many frames the text stays on screen

    # Start the music
    pygame.mixer.music.play()

    running = True
    while running:
        clock.tick(FPS)
        current_time = pygame.mixer.music.get_pos() / 1000.0

        # --- Event Handling ---
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            
            # Trigger hit if the user clicks the mouse (taps screen) OR presses ANY key
            if event.type == pygame.KEYDOWN or event.type == pygame.MOUSEBUTTONDOWN:
                if active_beats:
                    closest_beat = active_beats[0]
                    time_difference = abs(closest_beat - current_time)
                    
                    # Check which approximation window they fell into
                    if time_difference <= PERFECT_WINDOW:
                        score += 300
                        combo += 1
                        feedback_text = "PERFECT!"
                        feedback_color = GOLD
                        feedback_timer = int(FPS * 0.5) # Show for half a second
                        active_beats.pop(0) # Remove hit circle
                        
                    elif time_difference <= GREAT_WINDOW:
                        score += 100
                        combo += 1
                        feedback_text = "GREAT"
                        feedback_color = GREEN
                        feedback_timer = int(FPS * 0.5)
                        active_beats.pop(0)
                        
                    elif time_difference <= OK_WINDOW:
                        score += 50
                        combo += 1
                        feedback_text = "OK"
                        feedback_color = BLUE
                        feedback_timer = int(FPS * 0.5)
                        active_beats.pop(0)
                        
                    # If they tapped but the closest note isn't even in the OK window,
                    # we ignore the tap (or you could penalize them here).

        # --- Game Logic & Updating ---
        screen.fill(BLACK)

        # Draw the target hit line at the bottom
        pygame.draw.line(screen, GREEN, (0, HIT_LINE_Y), (WIDTH, HIT_LINE_Y), 5)

        # Draw the score and combo counters
        score_text = font.render(f"Score: {score}", True, WHITE)
        combo_text = font.render(f"Combo: {combo}", True, WHITE)
        screen.blit(score_text, (20, 20))
        screen.blit(combo_text, (20, 60))

        remaining_beats = []

        for beat_time in active_beats:
            time_until_hit = beat_time - current_time
            y_pos = HIT_LINE_Y - (time_until_hit * FALL_SPEED)

            # If the circle passed the OK window without being hit, it's a MISS
            if time_until_hit < -OK_WINDOW:
                combo = 0 # Break combo
                feedback_text = "MISS!"
                feedback_color = RED
                feedback_timer = int(FPS * 0.5)
                continue # Drops it from the game

            remaining_beats.append(beat_time)

            # Draw the circle if visible
            if y_pos > -CIRCLE_RADIUS and y_pos < HEIGHT + CIRCLE_RADIUS:
                pygame.draw.circle(screen, BLUE, (WIDTH // 2, int(y_pos)), CIRCLE_RADIUS)
                pygame.draw.circle(screen, WHITE, (WIDTH // 2, int(y_pos)), CIRCLE_RADIUS - 5)

        # Update active beats list
        active_beats = remaining_beats

        # Draw visual feedback ("PERFECT", "MISS", etc.) in the center of the screen
        if feedback_timer > 0:
            feedback_surf = feedback_font.render(feedback_text, True, feedback_color)
            screen.blit(feedback_surf, (WIDTH // 2 - feedback_surf.get_width() // 2, HEIGHT // 2 - 100))
            feedback_timer -= 1

        # Refresh the screen
        pygame.display.flip()

        # End game if music stops and no beats are left
        if not pygame.mixer.music.get_busy() and not active_beats:
            pygame.time.delay(2000)
            running = False

    pygame.quit()
    sys.exit()

if __name__ == '__main__':
    main()