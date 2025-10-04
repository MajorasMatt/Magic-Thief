import pygame
import os

pygame.init()

# Screen Setup
WIDTH, HEIGHT = 1200, 600
WIN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Magic Thief")

# Constants
FPS = 60
SPEED = 4
FONT = pygame.font.SysFont('arial', 30)
MESSAGES = ["Hello! I'm Marty the Magician!", "I'm here to guess your card.", "And your card is.....", 
            "The 3 of Clubs!", "Oh.....it's not?", "Ummm.....how about.....", "The King of Spades!", 
            "........................", "You know what? Just show me the card.",
            "Oh no!! That thief wiped your card!!", "We have to get it back!", "You did it! You defeated the thief!", 
            "And I see you got 3 hearts back as well!", "Which means your card must be..........", "THE 3 OF HEARTS!!!",
            ".....................", "You're joking, right.........", "Ugh, hold on.", "......four.....", "As I was saying...",
            "Your card issssssssss...", "THE 4 OF HEARTS!!!!!!", "Now, let's restore your card, shall we?"]
MAG_HIT = pygame.USEREVENT + 0
THIEF_HIT = pygame.USEREVENT + 1

# Character Setup

BG = pygame.transform.scale(pygame.image.load(os.path.join('Space.png')), (WIDTH, HEIGHT))
TITLE = pygame.transform.scale(pygame.image.load(os.path.join('Magic_Title.png')), (2048//3, 2048//3))
CARBIDE = pygame.transform.scale(pygame.image.load(os.path.join('Carbide.png')), (1152//2, 1146//2))
FIREBALL = pygame.transform.scale(pygame.image.load(os.path.join('Fireball.png')), (979//6, 1687//6))

MAGICIAN_WIDTH, MAGICIAN_HEIGHT = 2048//4, 2048//4

MAGICIAN_LOAD = [pygame.image.load(os.path.join('Magician.png')), pygame.image.load(os.path.join('Magician_Sad.png')), pygame.image.load(os.path.join('Magician_Mad.png'))]
MAGICIAN = [pygame.transform.scale(MAGICIAN_LOAD[0], (MAGICIAN_WIDTH, MAGICIAN_HEIGHT)), pygame.transform.scale(MAGICIAN_LOAD[1], (MAGICIAN_WIDTH, MAGICIAN_HEIGHT)), pygame.transform.scale(MAGICIAN_LOAD[2], (MAGICIAN_WIDTH, MAGICIAN_HEIGHT))]

THIEF = pygame.transform.scale(pygame.image.load(os.path.join('calamari.png')), (1446//8, 1403//8))

MAG_FULL_LOAD = pygame.image.load(os.path.join('Magician_Full.png'))
MAG_FULL = pygame.transform.scale(MAG_FULL_LOAD, (763//4, 1439//4))

NANO = pygame.transform.scale(pygame.image.load(os.path.join('Carbide.png')), (1152//8, 1146//8))

HEART = pygame.transform.scale(pygame.image.load(os.path.join('Heart.png')), (1062//14, 1389//14))

NANO2 = pygame.transform.scale(pygame.image.load(os.path.join('Carbide.png')), (1152//2, 1146//2))

###################################################################################################################################

def phase_six(hearts, mag_rect, mood, restore_flag, keys_pressed):
    WIN.blit(BG, (0, 0))

    WIN.blit(MAGICIAN[mood], (100, HEIGHT - MAGICIAN_HEIGHT))

    for heart in hearts:
        WIN.blit(HEART, (heart.x, heart.y))

    pygame.draw.rect(WIN, 'purple', [450, HEIGHT-155, 550, 140])
    pygame.draw.rect(WIN, 'black', [455, HEIGHT-150, 540, 130])

    pygame.draw.rect(WIN, 'purple', [660, HEIGHT-575, 305, 410])
    pygame.draw.rect(WIN, 'white', [665, HEIGHT-570, 295, 400])

    snip = FONT.render(MESSAGES[22], True, 'white')
    WIN.blit(snip, (460, HEIGHT-150))

    if keys_pressed[pygame.K_a]:
        restore_flag = 1

    if restore_flag == 1:
        if hearts[3].x != 700:
            WIN.blit(HEART, (hearts[3].x, hearts[3].y))
            hearts[3].x += 10
            hearts[3].y += 1
        if hearts[3].x == 700 and hearts[2].x != 700:
            WIN.blit(HEART, (hearts[2].x, hearts[2].y))
            hearts[2].x += 10
            hearts[2].y += 1
        if hearts[3].x == 700 and hearts[2].x == 700 and hearts[1].x != 700:
            WIN.blit(HEART, (hearts[1].x, hearts[1].y))
            hearts[1].x += 10
            hearts[1].y += 1
        if hearts[3].x == 700 and hearts[2].x == 700 and hearts[1].x == 700 and hearts[0].x != 700:
            WIN.blit(HEART, (hearts[0].x, hearts[0].y))
            hearts[0].x += 10
            hearts[0].y += 1

    return restore_flag, hearts

def phase_five(hearts, mag_rect2, thief_rect, thief_flag, nano_rect2, phase, active_message, done, message, counter):
    WIN.blit(BG, (0, 0))

    WIN.blit(HEART, (hearts[0].x, hearts[0].y))
    WIN.blit(HEART, (hearts[1].x, hearts[1].y))
    WIN.blit(HEART, (hearts[2].x, hearts[2].y))

    if thief_rect.y - 1 >= 220 and thief_flag == 0:
        thief_rect.y -= 2
        if thief_rect.y == 220:
            thief_flag = 1

    if thief_rect.y + 1 <= 400 and thief_flag == 1:
        thief_rect.y += 2
        if thief_rect.y == 400:
            thief_flag = 0

    WIN.blit(MAG_FULL, (mag_rect2.x, mag_rect2.y))

    WIN.blit(THIEF, (thief_rect.x-100, thief_rect.y))

    if mag_rect2.x != 400:
        mag_rect2.x += 5
    elif mag_rect2.x == 400:
        WIN.blit(NANO2, (nano_rect2.x, nano_rect2.y))
        if nano_rect2.x < 800:
            nano_rect2.x += 10
        elif nano_rect2.x < 1400:
            nano_rect2.x += 10
            WIN.blit(HEART, (hearts[3].x, hearts[3].y))
        elif nano_rect2.x == 1400:
            WIN.blit(HEART, (hearts[3].x, hearts[3].y))
            phase = 4
            active_message = 18
            done = False
            message = MESSAGES[active_message]
            counter = 0

    return mag_rect2, thief_rect, thief_flag, nano_rect2, phase, active_message, done, message, counter

def phase_four(hearts, mood, counter, active_message, message, keys_pressed, done, phase):
    WIN.blit(BG, (0, 0))

    WIN.blit(HEART, (hearts[0].x, hearts[0].y))
    WIN.blit(HEART, (hearts[1].x, hearts[1].y))
    WIN.blit(HEART, (hearts[2].x, hearts[2].y))

    if active_message == 16:
        mood = 1
    elif active_message in (17, 18):
        mood = 2
    else:
        mood = 0

    WIN.blit(MAGICIAN[mood], (100, HEIGHT - MAGICIAN_HEIGHT))

    pygame.draw.rect(WIN, 'purple', [450, HEIGHT-155, 550, 140])
    pygame.draw.rect(WIN, 'black', [455, HEIGHT-150, 540, 130])

    if counter < SPEED * len(message):
        counter += 1
    elif counter >= SPEED * len(message):
        done = True

    snip = FONT.render(message[0:counter//SPEED], True, 'white')
    WIN.blit(snip, (460, HEIGHT-150))

    if keys_pressed[pygame.K_RETURN] and done and active_message < len(MESSAGES) - 1 and active_message not in (17,):
        active_message += 1
        done = False
        message = MESSAGES[active_message]
        counter = 0

    if active_message == 17 and done:
        if keys_pressed[pygame.K_RETURN]:
            phase = 5

    if active_message >= 18:
        WIN.blit(HEART, (hearts[3].x, hearts[3].y))

    if active_message == 22 and done:
        if keys_pressed[pygame.K_RETURN]:
            phase = 6

    return mood, counter, active_message, message, done, phase

def phase_three(keys_pressed, phase, mag_rect, fire_rect1, fire_rect2, fire_flag, thief_rect, thief_flag, nano_rect, nano_count, cooldown, score, hearts):
    WIN.blit(BG, (0, 0))

    if keys_pressed[pygame.K_RIGHT] and mag_rect.x + 5 < 1000 - (763//4):
        mag_rect.x += 5
    if keys_pressed[pygame.K_LEFT] and mag_rect.x - 5 > 0:
        mag_rect.x -= 5

    if fire_rect1.y + 5 <= 720:
        fire_rect1.y += 5
        if fire_rect1.y >= 260:
            fire_flag = 1
        if fire_rect1.y == 720:
            fire_rect1.y = -200
            fire_rect1.x = mag_rect.x - 99

    if fire_rect2.y + 5 <= 720 and fire_flag == 1:
        fire_rect2.y += 5
        if fire_rect2.y == 720:
            fire_rect2.y = -200
            fire_rect2.x = mag_rect.x + 129

    if thief_rect.y - 1 >= 220 and thief_flag == 0:
        thief_rect.y -= 2
        if thief_rect.y == 220:
            thief_flag = 1

    if thief_rect.y + 1 <= 400 and thief_flag == 1:
        thief_rect.y += 2
        if thief_rect.y == 400:
            thief_flag = 0

    #pygame.draw.rect(WIN, (255,255,255), mag_rect)
    WIN.blit(MAG_FULL, (mag_rect.x, mag_rect.y))

    #pygame.draw.rect(WIN, (255,255,255), thief_rect)
    WIN.blit(THIEF, (thief_rect.x-100, thief_rect.y))

    if keys_pressed[pygame.K_SPACE] and nano_count == 0 and cooldown == 0:
        nano_rect.x = mag_rect.x + 140
        nano_count = 1

    if nano_count > 0 and nano_count <= 20:
        nano_rect.x += 10
        nano_count += 1
        #pygame.draw.rect(WIN, (255,0,0), nano_rect)
        WIN.blit(NANO, (nano_rect.x, nano_rect.y))
        if nano_count == 20:
            nano_count = 0
            cooldown = 100
            nano_rect.x = -600

    if cooldown > 0:
        cooldown -= 1

    #pygame.draw.rect(WIN, (255,0,0), fire_rect1)
    WIN.blit(FIREBALL, (fire_rect1.x-33, fire_rect1.y-125))
    #pygame.draw.rect(WIN, (0,255,0), fire_rect2)
    WIN.blit(FIREBALL, (fire_rect2.x-33, fire_rect2.y-125))

    if mag_rect.colliderect(fire_rect1) or mag_rect.colliderect(fire_rect2):
        pygame.event.post(pygame.event.Event(MAG_HIT))

    if thief_rect.colliderect(nano_rect):
        pygame.event.post(pygame.event.Event(THIEF_HIT))
        nano_rect.x = -600

    if score >= 1:
        WIN.blit(HEART, (hearts[0].x, hearts[0].y))
    if score >= 2:
        WIN.blit(HEART, (hearts[1].x, hearts[1].y))
    if score >= 3:
        WIN.blit(HEART, (hearts[2].x, hearts[2].y))

    if score == 3 and nano_count == 0 and cooldown == 0:
        phase = 4

    return mag_rect, fire_rect1, fire_rect2, fire_flag, thief_rect, thief_flag, nano_rect, nano_count, cooldown, score, phase

def phase_two(mood, thief_x, thief_dir, phase, active_message, done, message, counter):

    WIN.blit(BG, (0, 0))

    WIN.blit(THIEF, (thief_x, 100))

    WIN.blit(MAGICIAN[mood], (100, HEIGHT - MAGICIAN_HEIGHT))

    pygame.draw.rect(WIN, 'purple', [450, HEIGHT-155, 550, 140])
    pygame.draw.rect(WIN, 'black', [455, HEIGHT-150, 540, 130])

    pygame.draw.rect(WIN, 'purple', [660, HEIGHT-575, 305, 410])
    pygame.draw.rect(WIN, 'white', [665, HEIGHT-570, 295, 400])

    snip = FONT.render(message, True, 'white')
    WIN.blit(snip, (460, HEIGHT-150))

    if thief_x == 740:
        thief_dir = 1

    if thief_dir == 0:
        thief_x += 10
    elif thief_dir == 1:
        thief_x -= 10
        if thief_x == -200:
            phase = 1
            active_message = 9
            done = False
            message = MESSAGES[active_message]
            counter = 0

    return thief_x, thief_dir, phase, active_message, done, message, counter

def phase_one(mood, counter, active_message, message, keys_pressed, done, phase):

    WIN.blit(BG, (0, 0))

    WIN.blit(MAGICIAN[mood], (100, HEIGHT - MAGICIAN_HEIGHT))

    pygame.draw.rect(WIN, 'purple', [450, HEIGHT-155, 550, 140])
    pygame.draw.rect(WIN, 'black', [455, HEIGHT-150, 540, 130])

    if counter < SPEED * len(message):
        counter += 1
    elif counter >= SPEED * len(message):
        done = True

    snip = FONT.render(message[0:counter//SPEED], True, 'white')
    WIN.blit(snip, (460, HEIGHT-150))

    if keys_pressed[pygame.K_RETURN] and done and active_message < len(MESSAGES) - 1 and active_message not in (8, 10):
        active_message += 1
        done = False
        message = MESSAGES[active_message]
        counter = 0

    if active_message in (4, 5, 9, 10):
        mood = 1
    elif active_message == 8:
        mood = 2
    else:
        mood = 0

    if active_message == 8 and done:
        pygame.draw.rect(WIN, 'purple', [660, HEIGHT-575, 305, 410])
        pygame.draw.rect(WIN, 'white', [665, HEIGHT-570, 295, 400])
        if keys_pressed[pygame.K_a]:
            phase = 2

    if active_message == 10 and done:
        if keys_pressed[pygame.K_RETURN]:
            phase = 3
            active_message = 11
            done = False
            message = MESSAGES[active_message]
            counter = 0

    return mood, counter, active_message, message, done, phase

def title(title_x, title_flag, keys_pressed, phase):

    WIN.blit(BG, (0, 0))
    WIN.blit(CARBIDE, (title_x[0], 13))
    WIN.blit(FIREBALL, (title_x[1], 142))
    WIN.blit(TITLE, (title_x[2], -41))

    if title_x[0] <= 312 + 50 and title_flag == 0:
        title_x[0] += 1
        if title_x[0] == 362:
            title_flag = 1
    if title_x[0] >= 312 - 50 and title_flag == 1:
        title_x[0] -= 1
        if title_x[0] ==262:
            title_flag = 0

    if title_x[1] >= 506 - 50 and title_flag == 0:
        title_x[1] -= 1
        if title_x[1] == 456:
            title_flag = 1
    if title_x[1] <= 506 + 50 and title_flag == 1:
        title_x[1] += 1
        if title_x[1] == 556:
            title_flag = 0

    if keys_pressed[pygame.K_RETURN]:
        phase = 1

    return title_x, title_flag, phase

def main():

    clock = pygame.time.Clock()
    phase = 0
    mood = 0

    title_x = [312, 506, 259]
    title_flag = 0

    counter = 0
    active_message = 0
    message = MESSAGES[active_message]

    thief_x = -200
    thief_dir = 0

    mag_rect = pygame.Rect(100, 200, 130, 1439//4)
    fire_rect1 = pygame.Rect(100, -200, 100, 100)
    fire_rect2 = pygame.Rect(900, -200, 100, 100)
    fire_flag = 0

    thief_rect = pygame.Rect(1100, 400, 90, 180)
    thief_flag = 0
    nano_rect = pygame.Rect(0, 200, 1152//8, 1146//8)
    nano_count = 0
    cooldown = 0
    score = 0

    heart1 = pygame.Rect(10, 10, 1062//14, 1389//14)
    heart2 = pygame.Rect(100, 10, 1062//14, 1389//14)
    heart3 = pygame.Rect(190, 10, 1062//14, 1389//14)
    heart4 = pygame.Rect(280, 10, 1062//14, 1389//14)
    hearts = [heart1, heart2, heart3, heart4]

    mag_rect2 = pygame.Rect(100, 200, 130, 1439//4)
    nano_rect2 = pygame.Rect(440, 20, 1152//8, 1146//8)

    restore_flag = 0

    done = False

    run = True
    while run:
        clock.tick(FPS)
        keys_pressed = pygame.key.get_pressed()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False

            if event.type == MAG_HIT:
                mag_rect.x = 0

            if event.type == THIEF_HIT:
                score += 1

        if phase == 0:
            title_x, title_flag, phase = title(title_x, title_flag, keys_pressed, phase)
        elif phase == 1:
            mood, counter, active_message, message, done, phase = phase_one(mood, counter, active_message, message, keys_pressed, done, phase)
        elif phase == 2:
            thief_x, thief_dir, phase, active_message, done, message, counter = phase_two(mood, thief_x, thief_dir, phase, active_message, done, message, counter)
        elif phase == 3:
            mag_rect, fire_rect1, fire_rect2, fire_flag, thief_rect, thief_flag, nano_rect, nano_count, cooldown, score, phase = phase_three(keys_pressed, phase, mag_rect, fire_rect1, fire_rect2, fire_flag, thief_rect, thief_flag, nano_rect, nano_count, cooldown, score, hearts)
        elif phase == 4:
            mood, counter, active_message, message, done, phase = phase_four(hearts, mood, counter, active_message, message, keys_pressed, done, phase)
        elif phase == 5:
            mag_rect2, thief_rect, thief_flag, nano_rect2, phase, active_message, done, message, counter = phase_five(hearts, mag_rect2, thief_rect, thief_flag, nano_rect2, phase, active_message, done, message, counter)
        elif phase == 6:
            restore_flag, hearts = phase_six(hearts, mag_rect, mood, restore_flag, keys_pressed)

        pygame.display.update()
        
    pygame.quit()

if __name__ == "__main__":
    main()