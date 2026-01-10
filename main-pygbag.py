# Example file showing a circle moving on screen
import pygame

# pygame setup
pygame.init()
pygame.mixer.init()
screen = pygame.display.set_mode((1280, 720), pygame.FULLSCREEN | pygame.SCALED)
clock = pygame.time.Clock()
running = True
dt = 0
gameState = "room1"
blackScreenTimer = 0
# Load sound effect
blackScreenSound = pygame.mixer.Sound("Audio/door2.ogg")

# Load images once before the game loop
background_room1 = pygame.image.load("Images/consolebackground.png")
background_room1 = pygame.transform.scale(background_room1, (1280, 720))

background_room2 = pygame.image.load("Images/consolebackground2.png")
background_room2 = pygame.transform.scale(background_room2, (1280, 720))

background_room3 = pygame.image.load("Images/OUTSIDE.png")
background_room3 = pygame.transform.scale(background_room3, (1280, 720))

player_image = pygame.image.load("Images/consolekiko.png")
player_image = pygame.transform.scale(player_image, (200, 200))



cabin_image = pygame.image.load("Images/cabin.jpg")
cabin_image = pygame.transform.scale(cabin_image, (1280,720))

player_pos = pygame.Vector2(screen.get_width() / 2, screen.get_height() / 2)
player_pos.y = 450
player_pos.x = 600

showingBlackScreen = False

while running:
    # poll for events
    # pygame.QUIT event means the user clicked X to close your window
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # fill the screen with a color to wipe away anything from last frame
    screen.fill("purple")

    # Define door rectangles
    door1to2 = pygame.Rect(37, 200, 350, 325)
    door2to1 = pygame.Rect(37, 200, 350, 325)
    door2to3 = pygame.Rect(1500, 200, 350, 325)
   
   
    # Set current background based on game state
    if gameState == "room1":
        current_background = background_room1
    elif gameState == "room2":
        current_background = background_room2
    elif gameState == "room3":
        current_background = background_room3

    # Draw background
    screen.blit(current_background, (0, 0))

    # Create player rect at current position
    playerRect = player_image.get_rect()
    playerRect.topleft = (player_pos.x, player_pos.y)

    # Check collisions and handle room transitions
    if gameState == "room1":
        if playerRect.colliderect(door1to2):
            print("touched")
            player_pos.x = 750
            gameState = "room2"

    elif gameState == "room2":
        if playerRect.colliderect(door2to1):
            print("touched")
            player_pos.x = 750
            gameState = "room1"
        if playerRect.colliderect(door2to3):
            print("touched")
            blackScreenSound.play()
            player_pos.x = 100
            gameState = "room3"

    elif gameState == "room3":
        player_image = pygame.image.load("Images/revivedkiko.png")
        player_image = pygame.transform.scale(player_image, (200, 200))

        
        
        if blackScreenTimer <= 120:
            showingBlackScreen = True
            blackScreenTimer += 1
        else:
            showingBlackScreen = False


        if player_pos.x > 1280:
            screen.blit(cabin_image, (0,0))


    # Draw player
    screen.blit(player_image, (player_pos.x, player_pos.y))
    
    # black screen
    if showingBlackScreen:
        screen.fill("black")


    keys = pygame.key.get_pressed()
    if keys[pygame.K_w]:
        player_pos.y -= 300 * dt
    if keys[pygame.K_s]:
        player_pos.y += 300 * dt
    if keys[pygame.K_a]:
        player_pos.x -= 300 * dt
    if keys[pygame.K_d]:
        player_pos.x += 300 * dt



    # flip() the display to put your work on screen
    pygame.display.flip()

    # limits FPS to 60
    # dt is delta time in seconds since last frame, used for framerate-
    # independent physics.
    dt = clock.tick(60) / 1000

pygame.quit()
