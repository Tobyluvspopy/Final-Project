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

        if current_clothing is not None:
            screen.blit(current_clothing, (60, 420))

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

    pants1_button = pygame.image.load(os.path.join("assets", "bpants.png")).convert_alpha()
    pants2_button = pygame.image.load(os.path.join("assets", "ppants.png")).convert_alpha()
    pants3_button = pygame.image.load(os.path.join("assets", "pskirt.png")).convert_alpha()
    pants4_button = pygame.image.load(os.path.join("assets", "blpants_button.png")).convert_alpha()


    tops1_button = pygame.image.load(os.path.join("assets", "gtop_button.png")).convert_alpha()
    tops2_button = pygame.image.load(os.path.join("assets", "btop_button.png")).convert_alpha()
    tops3_button = pygame.image.load(os.path.join("assets", "swtop_button.png")).convert_alpha()
    tops4_button = pygame.image.load(os.path.join("assets", "pshirt_button.png")).convert_alpha()

    shoes1_button = pygame.image.load(os.path.join("assets", "bshoes_buttons.png")).convert_alpha()
    shoes2_button = pygame.image.load(os.path.join("assets", "pshoes_button.png")).convert_alpha()
    shoes3_button = pygame.image.load(os.path.join("assets", "blshoes_button.png")).convert_alpha()
    shoes4_button = pygame.image.load(os.path.join("assets", "rshoes_button.png")).convert_alpha()

    hats1_button = pygame.image.load(os.path.join("assets", "bhat_button.png")).convert_alpha()
    hats2_button = pygame.image.load(os.path.join("assets", "pbow_button.png")).convert_alpha()
    hats3_button = pygame.image.load(os.path.join("assets", "crown_button.png")).convert_alpha()
    hats4_button = pygame.image.load(os.path.join("assets", "ghat_button.png")).convert_alpha()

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
            if done_img.draw(screen):
                running = False
            if next_img.draw(screen):
                print ("next")
            if retry_img.draw(screen):
                current_clothing = None


        pygame.display.flip()



    

if __name__ == "__main__":
    main()