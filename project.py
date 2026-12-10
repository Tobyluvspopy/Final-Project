import pygame
import os


class Button():
    def __init__(self, x, y, image, scale):
        load_image = pygame.image.load(os.path.join("assets", image)).convert_alpha()

        width = load_image.get_width()
        height = load_image.get_height()
        self.image = pygame.transform.scale(load_image, (int(width * scale), int(height * scale)))

        vis_area = self.image.get_bounding_rect()
        self.rect = vis_area
        self.rect.topleft = (x + vis_area.x, y + vis_area.y)
        self.image_pos = (x, y)
        self.clicked = False
    def draw(self, screen, clicked):
        action = False
        pos = pygame.mouse.get_pos()

        if self.rect.collidepoint(pos) and clicked:
            action = True
        screen.blit(self.image, self.image_pos)

        return action

def closet(screen, current_clothing, outfit_button, outfit_full, clicked):
    if outfit_button.draw(screen, clicked):
        if current_clothing == outfit_full:
            current_clothing = None
        else:
            current_clothing = outfit_full
    return current_clothing


def loading_outfit(filename, width, height):
    img = pygame.image.load(os.path.join("assets", filename)).convert_alpha()
    return pygame.transform.scale(img, (width, height))

def main():
    pygame.init()
    pygame.mixer.music.load(os.path.join("assets", "bg_music.mp3"))
    pygame.mixer.music.set_volume(0.3)
    pygame.mixer.music.play()
    pygame.display.set_caption("Ducky's Closet")
    clock = pygame.time.Clock()

    screen_width, screen_height = 1000, 900
    screen = pygame.display.set_mode([screen_width, screen_height])

    intro_img = pygame.image.load(os.path.join("assets", "intro_img.png")).convert_alpha()
    intro_img = pygame.transform.scale(intro_img, (screen_width, screen_height))

    background = pygame.image.load(os.path.join("assets", "background_img.png")).convert_alpha()
    background = pygame.transform.scale(background, (screen_width, screen_height))



    done_img = Button(700, 35, "done_button.png", 0.5)
    next_img = Button(520, 40, "next_button.png", 0.5)
    retry_img = Button(250, 35, "retry_button.png", 0.5)

    pants1_button = Button(190, 130, "bjeans_button.png", 0.35)
    pants2_button = Button(280, 130, "ppants_button.png", 0.35)
    pants3_button = Button(190, 210, "pskirt_button.png", 0.35)
    pants4_button = Button(280, 210, "blpants_button.png", 0.35)

    tops1_button = Button(190, 130, "gtop_button.png", 0.35)
    tops2_button = Button(280, 130, "btop_button.png", 0.35)
    tops3_button = Button(190, 210, "swtop_button.png", 0.35)
    tops4_button = Button(280, 210, "ptop_button.png", 0.35)

    shoes1_button = Button(190, 130, "bshoes_button.png", 0.35)
    shoes2_button = Button(280, 130, "pshoes_button.png", 0.35)
    shoes3_button = Button(190, 210, "blshoes_button.png", 0.35)
    shoes4_button = Button(280, 210, "rshoes_button.png", 0.35)

    hats1_button = Button(190, 130, "bhat_button.png",0.35)
    hats2_button = Button(280, 130, "pbow_button.png",0.35)
    hats3_button = Button(190, 210, "crown_button.png",0.35)
    hats4_button = Button(280, 210, "ghat_button.png", 0.35)
  
    pants1_full = loading_outfit("blue_jeans.png", screen_width, screen_height)
    pants2_full = loading_outfit("pink_pants.png", screen_width, screen_height)
    pants3_full = loading_outfit("purple_skirt.png", screen_width, screen_height)
    pants4_full = loading_outfit("black_pants.png", screen_width, screen_height)


    tops1_full = loading_outfit("green_shirt.png", screen_width, screen_height)
    tops2_full = loading_outfit("blue_top.png", screen_width, screen_height)
    tops3_full =loading_outfit("jacket_top.png", screen_width, screen_height)
    tops4_full = loading_outfit("pink_blouse.png", screen_width, screen_height)
   

    shoes1_full = loading_outfit("brown_boots.png", screen_width, screen_height)
    shoes2_full = loading_outfit("pink_shoes.png", screen_width, screen_height)
    shoes3_full = loading_outfit("black_shoes.png", screen_width, screen_height)
    shoes4_full = loading_outfit("red_boots.png", screen_width, screen_height)


    hats1_full = loading_outfit("blue_fluffyhat.png", screen_width, screen_height)
    hats2_full = loading_outfit("pink_bow.png", screen_width, screen_height)
    hats3_full = loading_outfit("crown.png", screen_width, screen_height)
    hats4_full = loading_outfit("green_earmuffs.png", screen_width, screen_height)





    current_pants = None
    current_top = None
    current_shoes = None
    current_hat = None

    categories = ["pants", "tops", "shoes", "hats"]
    current_categories = 0


    game_section = "Intro"

    running = True
    while running:
        clicked = False
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            if event.type == pygame.KEYDOWN:

                if game_section == "Intro" and event.key == pygame.K_SPACE:
                    game_section = "game_start"
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                clicked = True

            

        if game_section == "Intro":
            screen.blit(intro_img, (0, 0))
        elif game_section == "game_start":
            screen.blit(background, (0, 0))
            active_category = categories[current_categories]
            if done_img.draw(screen, clicked):
                running = False
            if retry_img.draw(screen, clicked):
                 current_pants = None
                 current_top = None
                 current_shoes = None
                 current_hat = None

            if current_pants is not None:
                 screen.blit(current_pants, (0, 0))
            if current_top is not None:
                 screen.blit(current_top, (0, 0))
            if current_shoes is not None:
                 screen.blit(current_shoes, (0, 0))
            if current_hat is not None:
                 screen.blit(current_hat, (0, 0))

            if active_category == "pants":
                current_pants = closet(screen, current_pants, pants1_button, pants1_full, clicked)
                current_pants = closet(screen, current_pants, pants2_button, pants2_full, clicked)
                current_pants = closet(screen, current_pants, pants3_button, pants3_full, clicked)
                current_pants = closet(screen, current_pants, pants4_button, pants4_full, clicked)

            elif active_category == "tops":
                current_top = closet(screen, current_top, tops1_button, tops1_full, clicked)
                current_top = closet(screen, current_top, tops2_button, tops2_full, clicked)
                current_top = closet(screen, current_top, tops3_button, tops3_full, clicked)
                current_top = closet(screen, current_top, tops4_button, tops4_full, clicked)

            elif active_category == "shoes":
                current_shoes = closet(screen, current_shoes, shoes1_button, shoes1_full, clicked)
                current_shoes = closet(screen, current_shoes, shoes2_button, shoes2_full, clicked)
                current_shoes = closet(screen, current_shoes, shoes3_button, shoes3_full, clicked)
                current_shoes = closet(screen, current_shoes, shoes4_button, shoes4_full, clicked)

            elif active_category == "hats":
                current_hat = closet(screen, current_hat, hats1_button, hats1_full, clicked)
                current_hat = closet(screen, current_hat, hats2_button, hats2_full, clicked)
                current_hat = closet(screen, current_hat, hats3_button, hats3_full, clicked)
                current_hat = closet(screen, current_hat, hats4_button, hats4_full, clicked)

            if next_img.draw(screen, clicked):
                current_categories = (current_categories + 1) % len(categories)




        pygame.display.flip()

        clock.tick(60)



    

if __name__ == "__main__":
    main()