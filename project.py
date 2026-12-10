import pygame
import os


class Button():
    def __init__(self, x, y, image, scale):
        load_image = pygame.image.load(os.path.join("assets", image)).convert_alpha()
        width = load_image.get_width()
        height = load_image.get_height()
        self.image = pygame.transform.scale(load_image, (int(width * scale), int(height * scale)))
        self.rect = self.image.get_rect()
        self.rect.topleft = (x,y)
        self.clicked = False
    def draw(self, screen):
        action = False

        #get mouse pos.
        pos = pygame.mouse.get_pos()

        #check mouseover and clicked conditions

        if self.rect.collidepoint(pos):
            if pygame.mouse.get_pressed()[0] == 1 and self.clicked == False:
                self.clicked = True
                action = True
        
        if pygame.mouse.get_pressed()[0] == 0:
            self.clicked = False

        screen.blit(self.image,(self.rect.x, self.rect.y))

        return action

def closet(screen, current_clothing, outfit_button, outfit_full):
    if outfit_button.draw(screen):
        if current_clothing == outfit_full:
            current_clothing = None
        else:
            current_clothing = outfit_full

        return current_clothing


def main():
    pygame.init()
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
    tops4_button = Button(750, 210, "ptop_button.png", 0.35)

    shoes1_button = Button(190, 130, "bshoes_button.png", 0.35)
    shoes2_button = Button(280, 130, "pshoes_button.png", 0.35)
    shoes3_button = Button(190, 210, "blshoes_button.png", 0.35)
    shoes4_button = Button(280, 210, "rshoes_button.png", 0.35)

    hats1_button = Button(190, 130, "bhat_button.png",0.35)
    hats2_button = Button(280, 130, "pbow_button.png",0.35)
    hats3_button = Button(190, 210, "crown_button.png",0.35)
    hats4_button = Button(280, 210, "ghat_button.png", 0.35)
  
    pants1_full = pygame.image.load(os.path.join("assets", "blue_jeans.png")).convert_alpha()
    pants2_full = pygame.image.load(os.path.join("assets", "pink_pants.png")).convert_alpha()
    pants3_full = pygame.image.load(os.path.join("assets", "purple_skirt.png")).convert_alpha()
    pants4_full = pygame.image.load(os.path.join("assets", "black_pants.png")).convert_alpha()


    tops1_full = pygame.image.load(os.path.join("assets", "green_shirt.png")).convert_alpha()
    tops2_full = pygame.image.load(os.path.join("assets", "blue_top.png")).convert_alpha()
    tops3_full = pygame.image.load(os.path.join("assets", "jacket_top.png")).convert_alpha()
    tops4_full = pygame.image.load(os.path.join("assets", "pink_blouse.png")).convert_alpha()

    shoes1_full = pygame.image.load(os.path.join("assets", "brown_boots.png")).convert_alpha()
    shoes2_full = pygame.image.load(os.path.join("assets", "pink_shoes.png")).convert_alpha()
    shoes3_full = pygame.image.load(os.path.join("assets", "black_shoes.png")).convert_alpha()
    shoes4_full = pygame.image.load(os.path.join("assets", "red_boots.png")).convert_alpha()


    hats1_full = pygame.image.load(os.path.join("assets", "blue_fluffyhat.png")).convert_alpha()
    hats2_full = pygame.image.load(os.path.join("assets", "pink_bow.png")).convert_alpha()
    hats3_full = pygame.image.load(os.path.join("assets", "crown.png")).convert_alpha()
    hats4_full = pygame.image.load(os.path.join("assets", "green_earmuffs.png")).convert_alpha()



    current_pants = None
    current_top = None
    current_shoes = None
    current_hat = None

    categories = ["pants", "tops", "shoes", "hats"]
    current_categories = 0


    game_section = "Intro"

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            if event.type == pygame.KEYDOWN:

                if game_section == "Intro" and event.key == pygame.K_SPACE:
                    game_section = "game_start"

                    for item in [current_pants, current_top, current_shoes, current_hat,]:
                        if item is not None:
                            screen.blit(item, (60,420))

                    

        if game_section == "Intro":
            screen.blit(intro_img)
        elif game_section == "game_start":
            screen.blit(background)
            active_category = categories[current_categories]
            if done_img.draw(screen):
                running = False
            if retry_img.draw(screen):
                current_clothing = None
            if current_pants is not None:
                screen.blit(current_pants, (00, 000))
            if current_top is not None:
                screen.blit(current_top, (00, 000))
            if current_shoes is not None:
                screen.blit(current_shoes, (00, 000))
            if current_hat is not None:
                screen.blit(current_hat, (00, 000))

            if active_category == "pants":
                current_pants = closet(screen, current_pants, pants1_button, pants1_full)
                current_pants = closet(screen, current_pants, pants2_button, pants2_full)
                current_pants = closet(screen, current_pants, pants3_button, pants3_full)
                current_pants = closet(screen, current_pants, pants4_button, pants4_full)

            elif active_category == "tops":
                current_top = closet(screen, current_top, tops1_button, tops1_full)
                current_top = closet(screen, current_top, tops2_button, tops2_full)
                current_top = closet(screen, current_top, tops3_button, tops3_full)
                current_top = closet(screen, current_top, tops4_button, tops4_full)

            elif active_category == "shoes":
                current_shoes = closet(screen, current_shoes, shoes1_button, shoes1_full)
                current_shoes = closet(screen, current_shoes, shoes2_button, shoes2_full)
                current_shoes = closet(screen, current_shoes, shoes3_button, shoes3_full)
                current_shoes = closet(screen, current_shoes, shoes4_button, shoes4_full)

            elif active_category == "hats":
                current_hat = closet(screen, current_hat, hats1_button, hats1_full)
                current_hat = closet(screen, current_hat, hats2_button, hats2_full)
                current_hat = closet(screen, current_hat, hats3_button, hats3_full)
                current_hat = closet(screen, current_hat, hats4_button, hats4_full)

            if next_img.draw(screen):
                current_categories = (current_categories + 1) % len(categories)




        pygame.display.flip()



    

if __name__ == "__main__":
    main()