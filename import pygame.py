import pygame
import math

# Inicializa o Pygame
pygame.init()

# Configurações da tela (aumentando para uma resolução maior)
WIDTH, HEIGHT = 1200, 600  # Aumentando a tela para 1200x600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Sinuca")

# Carregar a imagem da mesa enviada como fundo
table_texture = pygame.image.load("mesa_sinuca.png")  # Certifique-se de que a imagem está no caminho correto

# Redimensionar a imagem para caber no tamanho da tela
table_texture = pygame.transform.scale(table_texture, (WIDTH, HEIGHT))

# Cores
WHITE = (255, 255, 255)
RED = (255, 0, 0)
YELLOW = (255, 255, 0)
BLACK = (0, 0, 0)

# Configurações da física
FRICTION = 0.98  # Ajustando o atrito para desacelerar as bolas de maneira mais realista
BALL_RADIUS = 15  # Aumentando o tamanho das bolas para se ajustar à nova resolução
POCKET_RADIUS = 50  # Ajustando o tamanho das caçapas para ser proporcional ao novo tamanho

# Definir as bordas da mesa
BORDER_LEFT = 40
BORDER_RIGHT = WIDTH - 40
BORDER_TOP = 40
BORDER_BOTTOM = HEIGHT - 40

# Grupos de bolas
lisas = list(range(1, 8))  # Bolas lisas de 1 a 7
listradas = list(range(9, 16))  # Bolas listradas de 9 a 15
bola_8 = 8  # Bola preta

# Caçapas (pockets) em seis posições da mesa
pockets = [
    (BORDER_LEFT, BORDER_TOP), (WIDTH // 2, BORDER_TOP), (BORDER_RIGHT, BORDER_TOP),   # Caçapas no topo
    (BORDER_LEFT, BORDER_BOTTOM), (WIDTH // 2, BORDER_BOTTOM), (BORDER_RIGHT, BORDER_BOTTOM)  # Caçapas na parte inferior
]

# Definir a vez do jogador
current_team = "player1"  # Jogador 1 começa

# Classe para representar as bolas
class Ball:
    def __init__(self, x, y, radius, color, number=None):
        self.x = x
        self.y = y
        self.radius = radius
        self.color = color
        self.number = number
        self.vel_x = 0
        self.vel_y = 0
        self.in_pocket = False

    def draw(self, screen):
        if not self.in_pocket:
            # Desenhar a bola
            pygame.draw.circle(screen, self.color, (int(self.x), int(self.y)), self.radius)
            # Desenhar o número na bola
            if self.number is not None:
                font = pygame.font.SysFont(None, 24)
                num_text = font.render(str(self.number), True, BLACK)
                screen.blit(num_text, (int(self.x) - self.radius // 2, int(self.y) - self.radius // 2))

    def move(self):
        if not self.in_pocket:
            # Movimenta a bola e reduz a velocidade para simular atrito
            self.x += self.vel_x
            self.y += self.vel_y
            self.vel_x *= FRICTION
            self.vel_y *= FRICTION

            # Limita as bordas da tela, exceto nas áreas das caçapas
            if not self.check_pocket_area():
                if self.x - self.radius < BORDER_LEFT or self.x + self.radius > BORDER_RIGHT:
                    self.vel_x = -self.vel_x  # Rebote nas bordas laterais
                if self.y - self.radius < BORDER_TOP or self.y + self.radius > BORDER_BOTTOM:
                    self.vel_y = -self.vel_y  # Rebote nas bordas superior e inferior

            # Verifica se a bola caiu em uma caçapa
            self.check_pocket()

    def check_collision(self, other):
        if not self.in_pocket and not other.in_pocket:
            dx = other.x - self.x
            dy = other.y - self.y
            dist = math.hypot(dx, dy)
            
            if dist < self.radius + other.radius:
                # Calcula o ângulo de colisão
                angle = math.atan2(dy, dx)
                sin = math.sin(angle)
                cos = math.cos(angle)

                # Rotaciona o sistema de coordenadas para alinhar com a colisão
                self_vel_rot = [self.vel_x * cos + self.vel_y * sin, self.vel_y * cos - self.vel_x * sin]
                other_vel_rot = [other.vel_x * cos + other.vel_y * sin, other.vel_y * cos - other.vel_x * sin]

                # Troca apenas as componentes de velocidade que estão na direção da colisão
                self_vel_rot[0], other_vel_rot[0] = other_vel_rot[0], self_vel_rot[0]

                # Desfaz a rotação para voltar ao sistema de coordenadas original
                self.vel_x = self_vel_rot[0] * cos - self_vel_rot[1] * sin
                self.vel_y = self_vel_rot[0] * sin + self_vel_rot[1] * cos
                other.vel_x = other_vel_rot[0] * cos - other_vel_rot[1] * sin
                other.vel_y = other_vel_rot[0] * sin + other_vel_rot[1] * cos

                # Resolve a sobreposição
                overlap = 0.5 * (self.radius + other.radius - dist + 1)
                self.x -= overlap * cos
                self.y -= overlap * sin
                other.x += overlap * cos
                other.y += overlap * sin

    def check_pocket(self):
        """Verifica se a bola caiu em uma caçapa"""
        for pocket in pockets:
            if math.hypot(self.x - pocket[0], self.y - pocket[1]) < POCKET_RADIUS:
                # A bola entra na caçapa e é removida da mesa
                self.in_pocket = True
                self.vel_x = 0
                self.vel_y = 0

    def check_pocket_area(self):
        """Verifica se a bola está perto das áreas das caçapas para não aplicar colisão na borda"""
        for pocket in pockets:
            if math.hypot(self.x - pocket[0], self.y - pocket[1]) < POCKET_RADIUS * 2:
                return True
        return False

# Função para desenhar a mesa com a textura de fundo
def draw_table():
    # Desenha a textura da mesa
    screen.blit(table_texture, (0, 0))  # Coloca a textura da mesa como fundo

# Função para organizar as bolas no triângulo (ajustado ao novo tamanho)
def setup_balls():
    balls = []
    rows = 5
    start_x = WIDTH - 200  # Ajuste para posicionar as bolas corretamente na nova resolução
    start_y = HEIGHT // 2
    
    ball_number = 1
    colors = [RED, YELLOW]  # Definindo cores para bolas ímpares e pares
    
    for row in range(rows):
        for i in range(row + 1):
            x = start_x - row * 25  # Ajuste para a direita
            y = start_y + (i - row / 2) * 2 * BALL_RADIUS
            color = colors[ball_number % 2]
            if ball_number == bola_8:
                color = BLACK  # Bola 8 é preta
            balls.append(Ball(x, y, BALL_RADIUS, color, ball_number))
            ball_number += 1
    
    return balls

# Configurações iniciais
cue_ball = Ball(WIDTH // 4, HEIGHT // 2, BALL_RADIUS, WHITE)  # Bola branca
balls = setup_balls()
balls.insert(0, cue_ball)  # Adiciona a bola branca no começo da lista

dragging = False
power = 0
angle = 0

# Função para exibir a vez de jogar
def display_turn():
    font = pygame.font.SysFont(None, 40)
    text = font.render(f"Vez do Jogador: {'1' if current_team == 'player1' else '2'}", True, WHITE)
    screen.blit(text, (WIDTH // 2 - 100, 20))

# Loop principal do jogo
running = True
while running:
    # Desenha a mesa com a textura
    draw_table()

    # Mostra a vez do jogador
    display_turn()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        # Controle do taco
        if event.type == pygame.MOUSEBUTTONDOWN:
            if math.hypot(event.pos[0] - cue_ball.x, event.pos[1] - cue_ball.y) < cue_ball.radius:
                dragging = True
        if event.type == pygame.MOUSEBUTTONUP:
            if dragging:
                dragging = False
                cue_ball.vel_x = power * math.cos(angle)
                cue_ball.vel_y = power * math.sin(angle)
                power = 0
                # Alternar entre jogadores após a tacada
                current_team = 'player2' if current_team == 'player1' else 'player1'

    # Se estiver arrastando o mouse, calcula a força e o ângulo
    if dragging:
        mouse_x, mouse_y = pygame.mouse.get_pos()
        dx = cue_ball.x - mouse_x
        dy = cue_ball.y - mouse_y
        angle = math.atan2(dy, dx)
        power = min(math.hypot(dx, dy) / 5, 20)  # Limita a força máxima
        pygame.draw.line(screen, WHITE, (cue_ball.x, cue_ball.y), (mouse_x, mouse_y), 3)

    # Atualiza a posição das bolas e verifica colisões
    for i, ball in enumerate(balls):
        ball.move()
        ball.draw(screen)
        for other_ball in balls[i+1:]:
            ball.check_collision(other_ball)

    pygame.display.flip()
    pygame.time.Clock().tick(60)

pygame.quit()

