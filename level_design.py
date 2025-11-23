from pygame import *

init()
WIDTH, HEIGHT = 800, 600
window = display.set_mode((WIDTH, HEIGHT))
clock = time.Clock()

player = Rect(200, 200, 50, 50)
speed = 10

# Завантажуємо картинку в програму. Картинка (або папка з картинками) обов'язково повинна знаходитись в папці з грою
g_block = image.load('asset_level/full_g_block.png')
# Змінюємо розміри картинці. (200, 60) - це Ширина та Висота
g_block = transform.scale(g_block, (200, 60))

# Можна завантажувати картинку та міняти їй розмір одним рядком:
h_block = transform.scale(image.load('asset_level/full_h_block.png'), (60, 200))

# Продовжуємо завантажувати картинки, які вам сподобались
# НЕ ОБОВ'ЯЗКОВО повторювати за прикладом
one_block = transform.scale(image.load('asset_level/one_block.png'), (60, 60))
big_rock = transform.scale(image.load('asset_level/big_rock.png'), (150, 150))
little_leaf = transform.scale(image.load('asset_level/little_leaf.png'), (60, 60))

while True:
    for e in event.get():
        if e.type == QUIT:
            quit()

    window.fill((0, 0, 0))

    draw.rect(window, (0, 255, 0), player)

    keys = key.get_pressed()
    if keys[K_a]:
        player.x -= speed
    if keys[K_d]:
        player.x += speed
    if keys[K_w]:
        player.y -= speed
    if keys[K_s]:
        player.y += speed

    # Відображаємо завантажені картинки в потрібному місці
    # В дужках вказуємо назву картинки, в ще одних дужках координати X та Y
    # Порядок відображення - ВАЖЛИВИЙ. Щоб картинка з каменем та листком знаходилися "позаду" блоків, відображаємо їх першими.
    window.blit(big_rock, (100, 370))
    window.blit(little_leaf, (550, 450))

    # Одну картинку можна відображати на екрані декілька разів
    # Продовжуємо створення рівня гри. НЕ ОБОВ'ЯЗКОВО повторювати за прикладом
    window.blit(g_block, (100, 500))
    window.blit(g_block, (280, 500))
    window.blit(g_block, (460, 500))
    window.blit(g_block, (650, 260))

    window.blit(h_block, (50, 40))
    window.blit(h_block, (50, 200))
    window.blit(h_block, (50, 360))
    window.blit(h_block, (650, 260))
    window.blit(h_block, (650, 340))

    window.blit(one_block, (400, 400))
    window.blit(one_block, (500, 300))

    display.update()
    clock.tick(60)