# Protótipo de Sinuca 2D — Python & Pygame

![Python](https://img.shields.io/badge/Python-3.x-3776AB?logo=python&logoColor=white)
![Pygame](https://img.shields.io/badge/Pygame-2D%20Physics-2ea44f)

Protótipo interativo de **Sinuca 2D** desenvolvido em **Python + Pygame**, com física contínua de atrito, colisões elásticas entre bolas via rotação de vetores, detecção das 6 caçapas da mesa, montagem automática do triângulo de 15 bolas (lisas, listradas e bola 8) e alternância de turnos entre dois jogadores.

---

## Demonstração visual

Textura da mesa utilizada como cenário do jogo (`1200×600` escalado a partir de `mesa_sinuca.png`):

![Mesa de sinuca utilizada no protótipo Pygame](mesa_sinuca.png)

---

## Loop do jogo e pipeline de física

```mermaid
flowchart LR
    IN[Mouse Drag na Bola Branca<br/>Calcula ângulo e força] --> LOOP[Game Loop 60 FPS]
    LOOP --> MOVE[Ball.move<br/>Atualiza posição + atrito 0.98]
    MOVE --> WALL[Rebote nas bordas<br/>exceto área das caçapas]
    WALL --> COL[Ball.check_collision<br/>Rotação de eixos + troca de<br/>velocidade normal + des-sobreposição]
    COL --> POCKET[Ball.check_pocket<br/>Verifica raio das 6 caçapas]
    POCKET --> DRAW[Renderiza mesa, bolas numeradas,<br/>linha de mira e turno]
```

### Mecânicas implementadas (`import pygame.py`)

| Elemento | Implementação |
| :--- | :--- |
| **Tacada interativa** | Clique e arraste a partir da bola branca; a linha guia mostra direção e intensidade (limitada a força máxima `20`). Ao soltar, aplica `vel_x = power * cos(angle)` e `vel_y = power * sin(angle)`. |
| **Física e atrito** | Desaceleração contínua com fator `FRICTION = 0.98` por frame a 60 FPS. |
| **Colisão elástica 2D** | Cálculo de distância euclidiana (`math.hypot`), ângulo de impacto (`math.atan2`), rotação do sistema de coordenadas para trocar apenas a componente normal da velocidade e correção de *overlap* para evitar bolas presas. |
| **Mesa e caçapas** | 6 caçapas (cantos e centros superior/inferior) com zona de exceção de rebote nas bordas (`check_pocket_area`). |
| **Setup e turnos** | Triângulo automático de 5 linhas (15 bolas numeradas + bola 8 preta) e indicador visual de turno entre Jogador 1 e Jogador 2. |

---

## O que foi aprendido

- **Estrutura de game loop em Pygame** com gerenciamento de eventos (`MOUSEBUTTONDOWN`, `MOUSEBUTTONUP`, `QUIT`), renderização em camadas e controle de taxa de quadros (`Clock().tick(60)`).
- **Física 2D e trigonometria aplicada**: decomposição vetorial, rotação de coordenadas para colisões elásticas entre círculos e resolução de sobreposição geométrica.
- **Programação Orientada a Objetos (POO)** encapsulando estado e comportamento de cada bola na classe `Ball`.

---

## Estrutura do projeto

```text
pasta-teste-pygame/
├── import pygame.py    # Código completo do protótipo de sinuca (225 linhas)
├── mesa_sinuca.png     # Textura de fundo da mesa de sinuca (1920×1080)
└── README.md
```

---

## Como rodar localmente

Requer **Python 3** com ambiente gráfico e a biblioteca **Pygame**:

```sh
pip install pygame
python3 "import pygame.py"
```
