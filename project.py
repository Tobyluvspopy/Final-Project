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


    game_section = "Intro"

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            if event.type == pygame.KEYDOWN:

                if game_section == "Intro" and event.key == pygame.K_SPACE:
                    game_section = "game_start"

        if game_section == "Intro":
            screen.blit(intro_img)
        elif game_section == "game_start":
            screen.blit(background)
        if done_img.draw(screen):
            next_img.draw(screen)
            retry_img.draw(screen)


        pygame.display.flip()



    

if __name__ == "__main__":
    main()