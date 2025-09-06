import pygame, sys, random
from pygame.math import Vector2

pygame.init()

BG_COLOR = (173, 204, 96)
SNAKE_COLOR = (43, 51, 24)

cell_size = 30
number_of_cells = 25

class Food:
   def __init__(self):
     self.position = self.generate_random_pos()
    
   def draw(self):
     food_rect = pygame.Rect(self.position.x * cell_size, self.position.y * cell_size, cell_size, cell_size)
     screen.blit(food_surface, food_rect)
     
   def generate_random_pos(self):
     x = random.randint(0, number_of_cells - 1)
     y = random.randint(0, number_of_cells - 1)
     position = Vector2(x, y)
     return position
     
class Snake:
   def __init__(self):
     self.body = [Vector2(6, 9), Vector2(5, 9), Vector2(4, 9)]
     self.direction = Vector2(1,0)
     self.add_segment = False
   
   def draw(self):
     for segment in self.body:
       segment_rect = (segment.x * cell_size, segment.y * cell_size, cell_size, cell_size)
       pygame.draw.rect(screen, SNAKE_COLOR, segment_rect, 0, 7)
       
   def update(self):
     self.body.insert(0, self.body[0] + self.direction)
     if self.add_segment == True:
       self.add_segment = False
     else:
      self.body.pop()   

class Game:
  def __init__(self):
    self.snake = Snake()
    self.food = Food()
    
  def draw(self):
    self.snake.draw()
    self.food.draw()  
    
  def update(self):
    self.snake.update()
    self.check_collision_with_food()
    
  def check_collision_with_food(self):
    if self.snake.body[0] == self.food.position:
      self.food.position = self.food.generate_random_pos()  
      self.snake.add_segment = True

screen = pygame.display.set_mode((cell_size*number_of_cells, cell_size*number_of_cells))

pygame.display.set_caption("Retro Snakes")

clock = pygame.time.Clock()

game = Game()

food_surface = pygame.image.load("Graphics/food.png")

SNAKE_UPDATE = pygame.USEREVENT

pygame.time.set_timer(SNAKE_UPDATE, 150)

while True:
  for event in pygame.event.get():
    if event.type == pygame.QUIT:
      pygame.quit()
      sys.exit()
    if event.type == SNAKE_UPDATE:
     game.update()
     
    if event.type == pygame.KEYDOWN:
      if event.key == pygame.K_UP and game.snake.direction != Vector2(0, 1):
        game.snake.direction = Vector2(0, -1)
      
      if event.key == pygame.K_DOWN and game.snake.direction != Vector2(0, -1):
        game.snake.direction = Vector2(0, 1)
                                
      if event.key == pygame.K_RIGHT and game.snake.direction != Vector2(-1, 0):
        game.snake.direction = Vector2(1, 0)
                                
      if event.key == pygame.K_LEFT and game.snake.direction != Vector2(1, 0):  
        game.snake.direction = Vector2(-1, 0)           
  
  # Drawing
  screen.fill(BG_COLOR)
  game.draw()
  
  pygame.display.update()
  clock.tick(60)
  