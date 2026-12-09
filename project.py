import pygame
import os


class Button():
    def __init__(self, x, y, image, scale):
        load_image = pygame.image.load(os.path.join("assets", image)).convert()
        width = load_image.get_width()
        height = load_image.get_height()
        self.image = pygame.transform.scale(load_image, (int(width * scale), int(height * scale)))
        self.rect = self.image.get_rect()
        self.rect.topleft = (x,y)

    def draw(self, screen):
        screen.blit(self.image,(self.rect.x, self.rect.y))


def main():
    pygame.init()
    pygame.display.set_caption("Ducky's Closet")
    clock = pygame.time.Clock()

    screen_width, screen_height = 1000, 900
    screen = pygame.display.set_mode([screen_width, screen_height])

    intro_img = pygame.image.load(os.path.join("assets", "intro_img.png")).convert()
    intro_img = pygame.transform.scale(intro_img, (screen_width, screen_height))

    background = pygame.image.load(os.path.join("assets", "background_img.png")).convert()
    background = pygame.transform.scale(background, (screen_width, screen_height))



    done_img = Button(100, 200, "done_button.png", 0.5)
    next_img = Button(450, 200, "next_button.png", 0.5)
    retry_img = Button(250, 200, "retry_button.png", 0.5)
    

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
            done_img.draw(screen)
            next_img.draw(screen)
            retry_img.draw(screen)


        pygame.display.flip()



    

if __name__ == "__main__":
    main()