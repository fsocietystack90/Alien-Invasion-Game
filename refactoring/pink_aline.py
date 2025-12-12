import pygame.image


class PinkAlien:

    def __init__(self,ai_game):

        self.screen = ai_game.screen
        self.screen_rect = ai_game.screen.get_rect()

        self.pinky_image = pygame.image.load('images/pinkalien.bmp')
        self.rect = self.pinky_image.get_rect()

        self.rect.center = self.screen_rect.center

    def blitme(self):
        """Draw the ship at its current location."""
        self.screen.blit(self.pinky_image, self.rect)