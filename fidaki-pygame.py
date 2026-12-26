import pygame
import time
import random
from threading import Timer

pygame.init()
pygame.font.init()

pygame.display.set_caption('Σκώληκες')


class App(object):
    def __init__(self):
        self.font = pygame.font.SysFont("monospace", 25)
        self.font2 = pygame.font.SysFont("Verdana", 50)
        self.width = 1240
        self.height = 840

        self.screen = pygame.display.set_mode((self.width, self.height))
        self.s = pygame.Surface((self.width, self.height), pygame.SRCALPHA)

        self.run = True
        self.first_run = True

        self.green = (0, 255, 0)

        self.yellow = (255, 255, 0)
        self.click_text = self.font2.render('Click to play', False, (255, 255, 255))

        self.main()

    @staticmethod
    def change_color(clr):
        r, g, b = clr
        g1 = g - 25
        b1 = b - 50

        clr = (r, g1, b1)
        return clr

    @staticmethod
    def change_coords(direction, coords):
        black_rect = coords[-1]
        coords.pop(-1)
        if direction == 'left':
            coords.insert(0, [coords[0][0] - 40, coords[0][1]])
        elif direction == 'right':
            coords.insert(0, [coords[0][0] + 40, coords[0][1]])
        elif direction == 'up':
            coords.insert(0, [coords[0][0], coords[0][1] - 40])
        elif direction == 'down':
            coords.insert(0, [coords[0][0], coords[0][1] + 40])

        return black_rect

    def game_over(self, start, alive_score=0, dead_score=0, winner_color=''):
        not_over = True
        self.s.fill((255, 255, 255, 40))
        self.screen.blit(self.s, (0, 0))

        if not start:
            if alive_score >= dead_score:
                gmov_text = f'{winner_color} snake wins!'
                if winner_color == 'Green':
                    self.score_a_total += 1
                else:
                    self.score_b_total += 1
            else:
                gmov_text = 'It\'s a tie'
            game_over_text = self.font2.render(gmov_text, False, (255, 255, 255))
            gmov_text_center = game_over_text.get_rect(center=(self.width / 2, self.height / 2.5))
            self.screen.blit(game_over_text, gmov_text_center)
            self.move_b = False

        else:
            self.move_b = True

        click_text_center = self.click_text.get_rect(center=(self.width / 2, self.height / 2))
        self.screen.blit(self.click_text, click_text_center)

        while not_over:
            for events in pygame.event.get():
                if events.type == pygame.QUIT:
                    pygame.quit()
                    not_over = False
                elif events.type == pygame.KEYDOWN:
                    if events.key == pygame.K_SPACE or events.key == pygame.K_RETURN:
                        self.screen.fill((20, 20, 20))
                        not_over = False
                    elif events.key == pygame.K_ESCAPE:
                        self.run = False
                        pygame.quit()
                        not_over = False
                elif events.type == pygame.MOUSEBUTTONDOWN:
                    if events.button == 1:
                        self.screen.fill((20, 20, 20))
                        not_over = False
            pygame.display.update()

    def move(self):
        while self.move_b:
            # pygame.draw.line(screen, (20, 20, 20), coords1[0], coords2[0], 3)

            if self.game_state:
                number = random.randint(0, 1)
                if number == 1:
                    last1 = App.change_coords(self.state, self.coords1)
                    last2 = App.change_coords(self.state2, self.coords2)
                else:
                    last2 = App.change_coords(self.state2, self.coords2)
                    last1 = App.change_coords(self.state, self.coords1)
                # pygame.draw.line(screen, (0, 0, 255), coords1[0], coords2[0], 3)

                pygame.draw.rect(self.screen, (20, 20, 20), [last1[0] - 20, last1[1] - 20, 40, 40])
                pygame.draw.rect(self.screen, (20, 20, 20), [last2[0] - 20, last2[1] - 20, 40, 40])

                self.lock1, self.lock2 = False, False
                self.new_speed = max(0.045, self.speed - self.wait / 2.0)
                print(self.new_speed)
                time.sleep(self.new_speed)

##            print(self.state)
##            print(self.coords1)

    def rect_create(self, x_pos, y_pos, rect_color):
        pygame.draw.rect(self.screen, rect_color, [x_pos - 20, y_pos - 20, 40, 40])

    def draw_snake(self, coords, c, drct):
        for k in coords:
            self.rect_create(k[0], k[1], c)
        if drct == 'left':
            pygame.draw.rect(self.screen, (0, 0, 0), [coords[0][0] - 15, coords[0][1] - 15, 10, 10])
            pygame.draw.rect(self.screen, (0, 0, 0), [coords[0][0] - 15, coords[0][1] + 5, 10, 10])

        elif drct == 'right':
            pygame.draw.rect(self.screen, (0, 0, 0), [coords[0][0] + 5, coords[0][1] - 15, 10, 10])
            pygame.draw.rect(self.screen, (0, 0, 0), [coords[0][0] + 5, coords[0][1] + 5, 10, 10])

        elif drct == 'up':
            pygame.draw.rect(self.screen, (0, 0, 0), [coords[0][0] - 15, coords[0][1] - 15, 10, 10])
            pygame.draw.rect(self.screen, (0, 0, 0), [coords[0][0] + 5, coords[0][1] - 15, 10, 10])

        elif drct == 'down':
            pygame.draw.rect(self.screen, (0, 0, 0), [coords[0][0] - 15, coords[0][1] + 5, 10, 10])
            pygame.draw.rect(self.screen, (0, 0, 0), [coords[0][0] + 5, coords[0][1] + 5, 10, 10])

    def draw_snakes(self, l):
        self.draw_snake(*l[0])
        self.draw_snake(*l[1])
        self.lista.reverse()
        

    def game(self):
        while self.game_state:
            if self.eaten:
                if self.streak1 >= 3:
                    if self.streak1 < 7:
                        self.clr1 = self.change_color(self.clr1)
                else:
                    self.clr1 = (255, 250, 250)

                if self.streak2 >= 3:
                    if self.streak2 < 7:
                        self.clr2 = self.change_color(self.clr2)
                else:
                    self.clr2 = (255, 250, 250)

            choice = random.randint(0, 1)
            pre_score_label = self.font.render('Green:' + str(self.pre_score), False, (20, 20, 20))
            self.screen.blit(pre_score_label, (5, 800))
            score_label = self.font.render('Green:' + str(self.score), False, self.clr1)
            self.screen.blit(score_label, (5, 800))

            pre_score_label2 = self.font.render('Yellow:' + str(self.pre_score2), False, (20, 20, 20))
            self.screen.blit(pre_score_label2, (1080, 800))
            score_label2 = self.font.render('Yellow:' + str(self.score2), False, self.clr2)
            self.screen.blit(score_label2, (1080, 800))

            tot_score_label = self.font.render('Total:' + str(self.score_a_total), False, (20, 20, 20))
            self.screen.blit(tot_score_label, (5, 760))
            tot_score_label = self.font.render('Total:' + str(self.score_a_total), False, self.clr1)
            self.screen.blit(tot_score_label, (5, 760))

            tot_score_label2 = self.font.render('Total:' + str(self.score_b_total), False, (20, 20, 20))
            self.screen.blit(tot_score_label2, (1080, 760))
            tot_score_label2 = self.font.render('Total:' + str(self.score_b_total), False, self.clr2)
            self.screen.blit(tot_score_label2, (1080, 760))

            if self.eaten:
                self.pre_score = self.score
                self.pre_score2 = self.score2

                while True:
                    if self.first:
                        self.apple_x = 600
                        self.apple_y = 400
                        break
                    else:
                        x = random.randint(0, 30)
                        y = random.randint(0, 16)
                        self.apple_x = x * 40
                        self.apple_y = y * 40
                    if not [self.apple_x + 20, self.apple_y + 20] in self.coords1 and not [self.apple_x + 20,
                                                                                           self.apple_y + 20] in self.coords2:
                        break

                pygame.draw.rect(self.screen, (255, 0, 0), [self.apple_x, self.apple_y, 40, 40])
                self.eaten = False
            # print(apple_x, apple_y)
            if self.first:
                Timer(0.0, self.move).start()
                self.first = False

            if [self.apple_x + 20, self.apple_y + 20] == self.coords1[0]:
                self.eaten = True
                self.got1 = True
                if self.streak1 >= 3:
                    self.inc1 = self.streak1 - 1
                else:
                    self.inc1 = 1

            if [self.apple_x + 20, self.apple_y + 20] == self.coords2[0]:
                self.eaten = True
                self.got2 = True
                if self.streak2 >= 3:
                    self.inc2 = self.streak2 - 1
                else:
                    self.inc2 = 1

            if self.got1 and self.got2:
                if choice == 1:
                    self.coords1.append(self.coords1[-1])
                    self.score += self.inc1
                    self.streak1 += 1
                    self.streak2 = 1
                    self.wait += 0.002
                else:
                    self.coords2.append(self.coords2[-1])
                    self.score2 += self.inc2
                    self.streak2 += 1
                    self.streak1 = 1
                    self.wait += 0.002
            elif self.got1:
                self.coords1.append(self.coords1[-1])
                self.score += self.inc1
                self.streak1 += 1
                self.streak2 = 1
                self.wait += 0.002
            elif self.got2:
                self.coords2.append(self.coords2[-1])
                self.score2 += self.inc2
                self.streak2 += 1
                self.streak1 = 1
                self.wait += 0.002

            self.got1, self.got2 = False, False

            if [self.apple_x + 20, self.apple_y + 20] in self.coords1 or [self.apple_x + 20,
                                                                          self.apple_y + 20] in self.coords2:
                pygame.draw.rect(self.screen, (20, 20, 20), [self.apple_x, self.apple_y, 40, 40])

            # self.green = (random.randint(0,255), random.randint(0,255), random.randint(0,255))
            # self.yellow = (random.randint(0,255), random.randint(0,255), random.randint(0,255))

            self.draw_snakes(self.lista)
            #self.draw_snake(self.coords1, self.green, self.state)
            #self.draw_snake(self.coords2, self.yellow, self.state2)

            if self.coords1[0][0] == -20 or self.coords1[0][0] == self.width + 20 or self.coords1[0][1] == -20 or \
                    self.coords1[0][
                        1] == self.height + 20:
                self.color = 'Yellow'
                self.score_a = self.score2
                self.score_b = self.score
                self.game_state = False
                self.crash1 = True

            if self.coords2[0][0] == -20 or self.coords2[0][0] == self.width + 20 or self.coords2[0][1] == -20 or \
                    self.coords2[0][
                        1] == self.height + 20:
                self.color = 'Green'
                self.score_a = self.score
                self.score_b = self.score2
                self.game_state = False
                self.crash2 = True

            if self.coords1[0] in self.coords1[1:]:
                self.color = 'Yellow'
                self.score_a = self.score2
                self.score_b = self.score
                self.game_state = False
                self.crash1 = True

            if self.coords2[0] in self.coords2[1:]:
                self.color = 'Green'
                self.score_a = self.score
                self.score_b = self.score2
                self.game_state = False
                self.crash2 = True

            if self.crash1 and self.crash2:
                num = random.randint(0, 1)
                if num == 1:
                    self.color = 'Green'
                    self.score_a = self.score
                    self.score_b = self.score2
                else:
                    self.color = 'Yellow'
                    self.score_a = self.score2
                    self.score_b = self.score
            self.crash1, self.crash2 = False, False

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.run = False
                    pygame.quit()

                elif event.type == pygame.KEYDOWN:
                    if not self.lock1:
                        if event.key == pygame.K_LEFT and self.state != 'right':
                            self.state = 'left'
                            self.lock1 = True

                        if event.key == pygame.K_RIGHT and self.state != 'left':
                            self.state = 'right'
                            self.lock1 = True

                        if event.key == pygame.K_UP and self.state != 'down':
                            self.state = 'up'
                            self.lock1 = True

                        if event.key == pygame.K_DOWN and self.state != 'up':
                            self.state = 'down'
                            self.lock1 = True

                    if not self.lock2:
                        if event.key == pygame.K_a and self.state2 != 'right':
                            self.state2 = 'left'
                            self.lock2 = True

                        if event.key == pygame.K_d and self.state2 != 'left':
                            self.state2 = 'right'
                            self.lock2 = True

                        if event.key == pygame.K_w and self.state2 != 'down':
                            self.state2 = 'up'
                            self.lock2 = True

                        if event.key == pygame.K_s and self.state2 != 'up':
                            self.state2 = 'down'
                            self.lock2 = True
            pygame.display.update()

    def main(self):
        self.score_a_total = 0
        self.score_b_total = 0
        while self.run:
            self.color = 'No'
            self.first = True
            self.coords1 = [[500, 420], [460, 420], [420, 420]]
            self.coords2 = [[740, 420], [780, 420], [820, 420]]
            self.state = 'right'
            self.state2 = 'left'

            self.lista = [[self.coords1, self.green, self.state], [self.coords2, self.yellow, self.state2]]

            self.eaten = True
            self.eaten2 = True
            self.score = 0
            self.pre_score = 0
            self.streak1 = 1
            self.score2 = 0
            self.pre_score2 = 0
            self.streak2 = 1
            self.score_a = 0
            self.score_b = 0

            self.apple_x, self.apple_y = 0, 0
            self.wait = 0.0
            self.game_state = True
            self.lock1 = False
            self.lock2 = False
            self.move_b = True
            self.crash1 = False
            self.crash2 = False
            self.got1 = False
            self.got2 = False
            self.inc1 = 0
            self.inc2 = 0
            self.clr1 = (255, 250, 250)
            self.speed = 0.08
            self.new_speed = self.speed
            self.clr2 = (255, 250, 250)

            if self.first_run:
                self.game_over(True)
                self.first_run = False

            self.game()
            self.game_over(False, self.score_a, self.score_b, self.color)


if __name__ == '__main__':
    App()
