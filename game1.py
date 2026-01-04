import pygame

pygame.init() 

score = 0



clock  = pygame.time.Clock()

display = pygame.display.set_mode((800, 400))
pygame.display.set_caption('Game Python5')
icon = pygame.image.load('backgraund/icon.jpg')
pygame.display.set_icon(icon)


throw_sound = pygame.mixer.Sound('sounds/throw.wav')


player_hp = 100
max_hp = 100

bg = pygame.image.load('backgraund/icon.png')
bg = pygame.transform.scale(bg, (800, 414))

walk_left = [
    pygame.image.load('herosprite/frame_1.png'),
    pygame.image.load('herosprite/frame_2.png'),
    pygame.image.load('herosprite/frame_3.png'),
    pygame.image.load('herosprite/frame_4.png'),
    pygame.image.load('herosprite/frame_5.png'),
    pygame.image.load('herosprite/frame_6.png'),
    pygame.image.load('herosprite/frame_7.png'),
    pygame.image.load('herosprite/frame_8.png'),
    pygame.image.load('herosprite/frame_9.png'),
    pygame.image.load('herosprite/frame_10.png')
]

font = pygame.font.SysFont("comicsans", 18, True)

bg_x = 0
player_x = 190
player_y = 270
player_count = 0

zombie_img = pygame.image.load('monst/Zombie.png')

level = 1
max_level = 3
zombie_speed = 2

def spawn_zombies(num):
    zombies = []
    for i in range(num):
        x = 700 + i * 60
        y = 200  # чтобы зомби не проваливались
        zombies.append({
            "img": zombie_img,
            "x": x,
            "y": y,
            "speed": zombie_speed,
            "hp": 50,
            "max_hp": 50
        })
    return zombies

zombies = spawn_zombies(level + 2)  # на 1 уровне 3 зомби

kunai_img = pygame.image.load('monst/kunai.png')
kunai_list = []

attack_cooldown = 0  # чтобы HP не уменьшался слишком быстро

run = True
while run:
    display.blit(bg, (bg_x, 0))
    display.blit(bg, (bg_x + 600, 0))
    display.blit(walk_left[player_count], (player_x, player_y))

    # Отрисовка и движение снарядов
    for kunai_rect in kunai_list[:]:
        kunai_rect.x += 10
        display.blit(kunai_img, (kunai_rect.x, kunai_rect.y))
        if kunai_rect.x > 800:
            kunai_list.remove(kunai_rect)

    # HP над персонажем
    hp_bar_width = 50
    hp_bar_height = 7
    hp_x = player_x + 10
    hp_y = player_y - 15
    pygame.draw.rect(display, (255, 0, 0), (hp_x, hp_y, hp_bar_width, hp_bar_height))
    current_hp_width = int((player_hp / max_hp) * hp_bar_width)
    pygame.draw.rect(display, (0, 255, 0), (hp_x, hp_y, current_hp_width, hp_bar_height))


    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False
            pygame.quit()
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                kunai_rect = kunai_img.get_rect(topleft=(player_x + 50, player_y + 20))
                kunai_list.append(kunai_rect)
                throw_sound.play()  # звук метания куная


    # Отрисовка и движение зомби
    for zombie in zombies[:]:
        display.blit(zombie["img"], (zombie["x"], zombie["y"]))

        # HP над зомби
        zombie_hp_bar_width = 50
        zombie_hp_bar_height = 7
        zombie_hp_x = zombie["x"] + 10
        zombie_hp_y = zombie["y"] - 15
        pygame.draw.rect(display, (255, 0, 0), (zombie_hp_x, zombie_hp_y, zombie_hp_bar_width, zombie_hp_bar_height))
        current_zombie_hp_width = int((zombie["hp"] / zombie["max_hp"]) * zombie_hp_bar_width)
        pygame.draw.rect(display, (0, 255, 0), (zombie_hp_x, zombie_hp_y, current_zombie_hp_width, zombie_hp_bar_height))

        # Движение к игроку (только по горизонтали)
        if zombie["x"] > player_x:
            zombie["x"] -= zombie["speed"]
        elif zombie["x"] < player_x:
            zombie["x"] += zombie["speed"]
        # # Если хотите, чтобы зомби шли и по вертикали, раскомментируйте:
        # if zombie["y"] > player_y:
        #     zombie["y"] -= zombie["speed"]
        # elif zombie["y"] < player_y:
        #     zombie["y"] += zombie["speed"]

        # Проверка столкновения с игроком
        zombie_rect = zombie["img"].get_rect(topleft=(zombie["x"], zombie["y"]))
        player_rect = walk_left[player_count].get_rect(topleft=(player_x, player_y))
        if zombie_rect.colliderect(player_rect):
            if attack_cooldown == 0:
                player_hp -= 10
                attack_cooldown = 30
                if player_hp <= 0:
                    print("Game Over! Your score: ", score)
                    run = False

        # Проверка попадания по зомби
        for kunai_rect in kunai_list[:]:
            if zombie_rect.colliderect(kunai_rect):
                zombie["hp"] -= 10
                kunai_list.remove(kunai_rect)
                if zombie["hp"] <= 0:
                    score += 1
                    zombies.remove(zombie)

    # Если все зомби убиты — следующий уровень
    if not zombies:
        level += 1
        if level > max_level:
            print("Вы прошли все уровни! Ваш счёт:", score)
            run = False
        else:
            zombies = spawn_zombies(level + 2)
            player_hp = max_hp  # восстановить здоровье

    text = font.render(f"Score: {score}   Level: {level}", 1, (255, 255, 255))
    display.blit(text, (10, 10))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False
            pygame.quit()
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                kunai_rect = kunai_img.get_rect(topleft=(player_x + 50, player_y + 20))
                kunai_list.append(kunai_rect)

    if attack_cooldown > 0:
        attack_cooldown -= 1

    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT]:
        player_x -= 5
    elif keys[pygame.K_RIGHT]:
        player_x += 5
    elif keys[pygame.K_UP]:
        player_y -= 5
    elif keys[pygame.K_DOWN]:
        player_y += 5

    player_count += 1
    if player_count >= len(walk_left):
        player_count = 0

    bg_x -= 2
    if bg_x <= -600:
        bg_x = 0

    pygame.display.update()
    clock.tick(30)
