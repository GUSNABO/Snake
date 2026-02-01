import pygame
import random
import sys

# --- Constants & Settings ---
SCREEN_WIDTH = 600
SCREEN_HEIGHT = 600
GRID_SIZE = 20
GRID_WIDTH = SCREEN_WIDTH // GRID_SIZE
GRID_HEIGHT = SCREEN_HEIGHT // GRID_SIZE
FPS = 15  # Slightly faster than original for smoothness

# Colors
COLOR_BG = (30, 30, 30)        # Dark Gray
COLOR_GRID = (40, 40, 40)      # Slightly lighter gray for grid lines
COLOR_SNAKE = (0, 255, 100)    # Bright Green
COLOR_SNAKE_HEAD = (0, 200, 80) # Darker Green
COLOR_FOOD = (255, 60, 60)     # Red
COLOR_TEXT = (255, 255, 255)
COLOR_OVERLAY = (0, 0, 0, 150) # Semi-transparent black

# Directions
UP = (0, -1)
DOWN = (0, 1)
LEFT = (-1, 0)
RIGHT = (1, 0)

class Snake:
    def __init__(self):
        self.reset()
        self.color = COLOR_SNAKE

    def reset(self):
        # Start in the middle
        self.body = [
            (GRID_WIDTH // 2, GRID_HEIGHT // 2),
            (GRID_WIDTH // 2, GRID_HEIGHT // 2 + 1),
            (GRID_WIDTH // 2, GRID_HEIGHT // 2 + 2)
        ]
        self.direction = UP
        self.next_direction = UP
        self.grow_pending = 0
        self.score = 0

    def handle_input(self, event):
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP and self.direction != DOWN:
                self.next_direction = UP
            elif event.key == pygame.K_DOWN and self.direction != UP:
                self.next_direction = DOWN
            elif event.key == pygame.K_LEFT and self.direction != RIGHT:
                self.next_direction = LEFT
            elif event.key == pygame.K_RIGHT and self.direction != LEFT:
                self.next_direction = RIGHT

    def move(self, wrap=True):
        self.direction = self.next_direction
        
        # Calculate new head position
        head_x, head_y = self.body[0]
        dx, dy = self.direction
        new_head = (head_x + dx, head_y + dy)
        
        if wrap:
            # Wrapping logic
            new_head = (new_head[0] % GRID_WIDTH, new_head[1] % GRID_HEIGHT)
        else:
            # Wall collision logic
            if not (0 <= new_head[0] < GRID_WIDTH and 0 <= new_head[1] < GRID_HEIGHT):
                return False # Hit wall

        # Collision with self
        if new_head in self.body:
            return False # Collision detected

        self.body.insert(0, new_head)
        
        if self.grow_pending > 0:
            self.grow_pending -= 1
        else:
            self.body.pop() # Remove tail
            
        return True # Move successful

    def grow(self):
        self.grow_pending += 1
        self.score += 10 # 10 Points per food

    def draw(self, surface):
        for i, (x, y) in enumerate(self.body):
            rect = pygame.Rect(x * GRID_SIZE, y * GRID_SIZE, GRID_SIZE, GRID_SIZE)
            if i == 0:
                pygame.draw.rect(surface, COLOR_SNAKE_HEAD, rect, border_radius=4)
                # Eyes
                eye_radius = 2
                if self.direction == UP:
                    pygame.draw.circle(surface, (0,0,0), (rect.left + 5, rect.top + 5), eye_radius)
                    pygame.draw.circle(surface, (0,0,0), (rect.right - 5, rect.top + 5), eye_radius)
                elif self.direction == DOWN:
                    pygame.draw.circle(surface, (0,0,0), (rect.left + 5, rect.bottom - 5), eye_radius)
                    pygame.draw.circle(surface, (0,0,0), (rect.right - 5, rect.bottom - 5), eye_radius)
                elif self.direction == LEFT:
                    pygame.draw.circle(surface, (0,0,0), (rect.left + 5, rect.top + 5), eye_radius)
                    pygame.draw.circle(surface, (0,0,0), (rect.left + 5, rect.bottom - 5), eye_radius)
                elif self.direction == RIGHT:
                    pygame.draw.circle(surface, (0,0,0), (rect.right - 5, rect.top + 5), eye_radius)
                    pygame.draw.circle(surface, (0,0,0), (rect.right - 5, rect.bottom - 5), eye_radius)

            else:
                pygame.draw.rect(surface, self.color, rect, border_radius=2)

class Food:
    def __init__(self):
        self.position = (0, 0)
        self.color = COLOR_FOOD
        self.respawn([])

    def respawn(self, snake_body):
        while True:
            x = random.randint(0, GRID_WIDTH - 1)
            y = random.randint(0, GRID_HEIGHT - 1)
            if (x, y) not in snake_body:
                self.position = (x, y)
                break

    def draw(self, surface):
        x, y = self.position
        center = (x * GRID_SIZE + GRID_SIZE // 2, y * GRID_SIZE + GRID_SIZE // 2)
        radius = GRID_SIZE // 2 - 2
        pygame.draw.circle(surface, self.color, center, radius)

class Game:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("Modern Snake")
        self.clock = pygame.time.Clock()
        self.font = pygame.font.Font(None, 40)
        self.large_font = pygame.font.Font(None, 60)
        
        self.snake = Snake()
        self.food = Food()
        self.food.respawn(self.snake.body)
        
        self.state = "MENU" # MENU, PLAYING, GAMEOVER
        self.mode = "CLASSIC" # CLASSIC, BOX, ARCADE
        self.game_speed = FPS
        
    def draw_grid(self):
        for x in range(0, SCREEN_WIDTH, GRID_SIZE):
            pygame.draw.line(self.screen, COLOR_GRID, (x, 0), (x, SCREEN_HEIGHT))
        for y in range(0, SCREEN_HEIGHT, GRID_SIZE):
            pygame.draw.line(self.screen, COLOR_GRID, (0, y), (SCREEN_WIDTH, y))

    def draw_text(self, text, font, color, center_pos):
        surface = font.render(text, True, color)
        rect = surface.get_rect(center=center_pos)
        self.screen.blit(surface, rect)

    def run(self):
        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                
                if self.state == "MENU":
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_SPACE:
                            self.snake.reset()
                            self.food.respawn(self.snake.body)
                            self.state = "PLAYING"
                            self.game_speed = FPS
                        elif event.key == pygame.K_1:
                            self.mode = "CLASSIC"
                        elif event.key == pygame.K_2:
                            self.mode = "BOX"
                        elif event.key == pygame.K_3:
                            self.mode = "ARCADE"
                
                elif self.state == "PLAYING":
                    self.snake.handle_input(event)
                
                elif self.state == "GAMEOVER":
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_r:
                            self.snake.reset()
                            self.food.respawn(self.snake.body)
                            self.state = "PLAYING"
                            self.game_speed = FPS
                        elif event.key == pygame.K_q:
                            pygame.quit()
                            sys.exit()
                        elif event.key == pygame.K_m:
                            self.state = "MENU"

            # Update
            if self.state == "PLAYING":
                should_wrap = (self.mode == "CLASSIC")
                alive = self.snake.move(wrap=should_wrap)
                
                if not alive:
                    self.state = "GAMEOVER"
                
                # Check food
                if self.snake.body[0] == self.food.position:
                    self.snake.grow()
                    self.food.respawn(self.snake.body)
                    
                    # Arcade Mode Speed Up
                    if self.mode == "ARCADE":
                         self.game_speed += 0.5 # Increase speed slightly with every food

            # Draw
            self.screen.fill(COLOR_BG)
            
            if self.state == "MENU":
                 self.draw_text("SNAKE", self.large_font, COLOR_SNAKE, (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 4))
                 
                 # Mode Selection UI
                 self.draw_text(f"Mode: {self.mode}", self.font, (255, 200, 50), (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 40))
                 self.draw_text("1: Classic (Wrap)", self.font, COLOR_TEXT if self.mode == "CLASSIC" else (100,100,100), (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))
                 self.draw_text("2: Box (Walls Kill)", self.font, COLOR_TEXT if self.mode == "BOX" else (100,100,100), (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 40))
                 self.draw_text("3: Arcade (Speed Up)", self.font, COLOR_TEXT if self.mode == "ARCADE" else (100,100,100), (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 80))
                 
                 self.draw_text("Press SPACE to Start", self.font, COLOR_TEXT, (SCREEN_WIDTH // 2, SCREEN_HEIGHT - 60))
            
            elif self.state == "PLAYING":
                self.draw_grid()
                self.food.draw(self.screen)
                self.snake.draw(self.screen)
                # Score
                score_text = self.font.render(f"Score: {self.snake.score}", True, COLOR_TEXT)
                self.screen.blit(score_text, (10, 10))
                if self.mode == "ARCADE":
                     speed_text = self.font.render(f"Speed: {int(self.game_speed)}", True, (200, 200, 50))
                     self.screen.blit(speed_text, (SCREEN_WIDTH - 150, 10))
            
            elif self.state == "GAMEOVER":
                self.draw_grid()
                self.food.draw(self.screen)
                self.snake.draw(self.screen)
                
                # Overlay
                overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
                overlay.fill(COLOR_OVERLAY)
                self.screen.blit(overlay, (0,0))
                
                self.draw_text("GAME OVER", self.large_font, (255, 50, 50), (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 3))
                self.draw_text(f"Mode: {self.mode}", self.font, (255, 200, 50), (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 40))
                self.draw_text(f"Final Score: {self.snake.score}", self.font, COLOR_TEXT, (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))
                self.draw_text("R: Restart | Q: Quit | M: Menu", self.font, (200, 200, 200), (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 60))

            pygame.display.flip()
            self.clock.tick(self.game_speed)

if __name__ == "__main__":
    game = Game()
    game.run()
