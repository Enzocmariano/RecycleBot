import pygame
import random
import ctypes


# ==================================================
# 1. CONFIGURAÇÕES GERAIS
# ==================================================

PONTUACAO = 0
PONTOS_POR_DESCARTE = 10

TAMANHO_QUADRADO = 100
MARGEM = 20

LARGURA_ROBO = 100
ALTURA_ROBO = 110

LARGURA_LIXEIRA = 100
ALTURA_LIXEIRA = 150

LARGURA_LIXO = 80
ALTURA_LIXO = 80

VELOCIDADE = 150
VELOCIDADE_INICIAL = 0
# ==================================================
# 2. INICIALIZAÇÃO DO PYGAME E DA JANELA
# ==================================================

pygame.init()

fontes_mesagem = pygame.font.SysFont("Arial", 25)
mensage = "Bem-vindo ao RecycleBot!"

fontes_pontuacao = pygame.font.SysFont("Arial", 25)
mensage_pontuacao = f"Pontuação: {PONTUACAO}"

fontes_mochila = pygame.font.SysFont("Arial", 25)

janela = pygame.display.set_mode((0, 0), pygame.RESIZABLE)

# Maximiza a janela no Windows
ctypes.windll.user32.ShowWindow(
    pygame.display.get_wm_info()["window"], 3
)

pygame.event.pump()

# Dimensões da tela
LARGURA_TELA = janela.get_width()
ALTURA_TELA = janela.get_height()

pygame.display.set_caption("RecycleBot")


# ==================================================
# 3. CARREGAMENTO DAS IMAGENS
# ==================================================

# Robô
imagem_robo = pygame.image.load(
    "imagens/robo.png"
).convert_alpha()

# Fundo
imagem_fundo = pygame.image.load(
    "imagens/mapa.png"
).convert()

# Lixeiras
imagem_lixeira_papel = pygame.image.load(
    "imagens/lixeira_papel.png"
).convert_alpha()

imagem_lixeira_plastico = pygame.image.load(
    "imagens/lixeira_plastico.png"
).convert_alpha()

imagem_lixeira_metal = pygame.image.load(
    "imagens/lixeira_metal.png"
).convert_alpha()

imagem_lixeira_organico = pygame.image.load(
    "imagens/lixeira_organico.png"
).convert_alpha()

imagem_lixeira_vidro = pygame.image.load(
    "imagens/lixeira_vidro.png"
).convert_alpha()

imagem_lixeira_bateria = pygame.image.load(
    "imagens/lixeira_bateria.png"
).convert_alpha()

# Lixos
imagem_lixo_papel = pygame.image.load(
    "imagens/lixo_papel.png"
).convert_alpha()

imagem_lixo_plastico = pygame.image.load(
    "imagens/lixo_plastico.png"
).convert_alpha()

imagem_lixo_metal = pygame.image.load(
    "imagens/lixo_metal.png"
).convert_alpha()

imagem_lixo_organico = pygame.image.load(
    "imagens/lixo_organico.png"
).convert_alpha()

imagem_lixo_vidro = pygame.image.load(
    "imagens/lixo_vidro.png"
).convert_alpha()

imagem_lixo_bateria = pygame.image.load(
    "imagens/lixo_bateria.png"
).convert_alpha()


# ==================================================
# 4. REDIMENSIONAMENTO DAS IMAGENS
# ==================================================

# Robô
imagem_robo = pygame.transform.smoothscale(
    imagem_robo,
    (LARGURA_ROBO, ALTURA_ROBO)
)

# Fundo
imagem_fundo = pygame.transform.smoothscale(
    imagem_fundo,
    (LARGURA_TELA, ALTURA_TELA)
)

# Lixeiras
imagem_lixeira_papel = pygame.transform.smoothscale(
    imagem_lixeira_papel,
    (LARGURA_LIXEIRA, ALTURA_LIXEIRA)
)

imagem_lixeira_plastico = pygame.transform.smoothscale(
    imagem_lixeira_plastico,
    (LARGURA_LIXEIRA, ALTURA_LIXEIRA)
)

imagem_lixeira_metal = pygame.transform.smoothscale(
    imagem_lixeira_metal,
    (LARGURA_LIXEIRA, ALTURA_LIXEIRA)
)

imagem_lixeira_organico = pygame.transform.smoothscale(
    imagem_lixeira_organico,
    (LARGURA_LIXEIRA, ALTURA_LIXEIRA)
)

imagem_lixeira_vidro = pygame.transform.smoothscale(
    imagem_lixeira_vidro,
    (LARGURA_LIXEIRA, ALTURA_LIXEIRA)
)

imagem_lixeira_bateria = pygame.transform.smoothscale(
    imagem_lixeira_bateria,
    (LARGURA_LIXEIRA, ALTURA_LIXEIRA)
)

# Lixos
imagem_lixo_papel = pygame.transform.smoothscale(
    imagem_lixo_papel,
    (LARGURA_LIXO, ALTURA_LIXO)
)

imagem_lixo_plastico = pygame.transform.smoothscale(
    imagem_lixo_plastico,
    (LARGURA_LIXO, ALTURA_LIXO)
)

imagem_lixo_metal = pygame.transform.smoothscale(
    imagem_lixo_metal,
    (LARGURA_LIXO, ALTURA_LIXO)
)

imagem_lixo_organico = pygame.transform.smoothscale(
    imagem_lixo_organico,
    (LARGURA_LIXO, ALTURA_LIXO)
)

imagem_lixo_vidro = pygame.transform.smoothscale(
    imagem_lixo_vidro,
    (LARGURA_LIXO, ALTURA_LIXO)
)

imagem_lixo_bateria = pygame.transform.smoothscale(
    imagem_lixo_bateria,
    (LARGURA_LIXO, ALTURA_LIXO)
)


# ==================================================
# 5. CONFIGURAÇÃO DO MAPA
# ==================================================

ALTURA_PAINEL = 130
ESPACO_MAPA = 20

# Calcula o tamanho disponível para o mapa
COLUNAS = (LARGURA_TELA - 2 * MARGEM) // TAMANHO_QUADRADO

LINHAS = (
    ALTURA_TELA - ALTURA_PAINEL - ESPACO_MAPA - 2 * MARGEM
) // TAMANHO_QUADRADO

LARGURA_MAPA = COLUNAS * TAMANHO_QUADRADO
ALTURA_MAPA = LINHAS * TAMANHO_QUADRADO

# Centraliza o mapa na área abaixo do painel
INICIO_X = (LARGURA_TELA - LARGURA_MAPA) // 2

INICIO_Y = (
    ALTURA_PAINEL + ESPACO_MAPA
    + (ALTURA_TELA - ALTURA_PAINEL - ESPACO_MAPA - ALTURA_MAPA) // 2
)


# ==================================================
# 6. VARIÁVEIS DO ROBÔ
# ==================================================

robo_x = 2
robo_y = 2

# None significa que o robô está sem lixo
mochila = None

mensage_mochila = f"Mochila: Vazia"

# ==================================================
# 7. VARIÁVEIS DO LIXO
# ==================================================

lixo_x = 3
lixo_y = 3

tipo = "Papel"
lixo_no_chao = True

TIPOS_LIXO = [
    "Papel",
    "Plastico",
    "Metal",
    "Organico",
    "Vidro",
    "bateria"
]


# ==================================================
# 8. CONFIGURAÇÃO DAS LIXEIRAS
# ==================================================

def lixeiras():
    return [
        (0, 0),
        (2, 0),
        (4, 0),
        (6, 0),
        (8, 0),
        (10, 0)
    ]


TIPOS_LIXEIRA = [
    "Papel",
    "Plastico",
    "Metal",
    "Organico",
    "Vidro",
    "bateria"
]


# ==================================================
# 9. FUNÇÃO PARA GERAR LIXO ALEATORIAMENTE
# ==================================================

def gerar_lixo():
    global lixo_x, lixo_y, lixo_no_chao, tipo

    while True:
        novo_x = random.randint(0, COLUNAS - 1)
        novo_y = random.randint(0, LINHAS - 1)

        if (
            (novo_x, novo_y) != (robo_x, robo_y)
            and (novo_x, novo_y) not in lixeiras()
        ):
            lixo_x = novo_x
            lixo_y = novo_y
            tipo = random.choice(TIPOS_LIXO)
            lixo_no_chao = True
            break


# ==================================================
# 10. FUNÇÃO PARA DESENHAR O LIXO
# ==================================================

def desenhar_lixo():

    imagens = {
        "Papel": imagem_lixo_papel,
        "Plastico": imagem_lixo_plastico,
        "Metal": imagem_lixo_metal,
        "Organico": imagem_lixo_organico,
        "Vidro": imagem_lixo_vidro,
        "bateria": imagem_lixo_bateria
    }

    if lixo_no_chao:

        imagem = imagens[tipo]

        posicao_x = (
            INICIO_X
            + lixo_x * TAMANHO_QUADRADO
            + TAMANHO_QUADRADO // 2
            - LARGURA_LIXO // 2
        )

        posicao_y = (
            INICIO_Y
            + lixo_y * TAMANHO_QUADRADO
            + TAMANHO_QUADRADO // 2
            - ALTURA_LIXO // 2
        )

        janela.blit(imagem, (posicao_x, posicao_y))


# ==================================================
# 11. FUNÇÃO PARA DESENHAR AS LIXEIRAS
# ==================================================

def desenhar_lixeiras():

    imagens = [
        imagem_lixeira_papel,
        imagem_lixeira_plastico,
        imagem_lixeira_metal,
        imagem_lixeira_organico,
        imagem_lixeira_vidro,
        imagem_lixeira_bateria
    ]

    for posicao, imagem in zip(lixeiras(), imagens):

        x, y = posicao

        posicao_x = (
            INICIO_X
            + x * TAMANHO_QUADRADO
            + TAMANHO_QUADRADO // 2
            - LARGURA_LIXEIRA // 2
        )

        posicao_y = (
            INICIO_Y
            + y * TAMANHO_QUADRADO
            + TAMANHO_QUADRADO // 2
            - ALTURA_LIXEIRA // 2
        )

        janela.blit(imagem, (posicao_x, posicao_y))


# ==================================================
# 12. LOOP PRINCIPAL DO JOGO
# ==================================================

rodando = True

while rodando:

    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            rodando = False

    if not rodando:
        break
    # --------------------------------------------------
    # DESENHAR O FUNDO
    # --------------------------------------------------

    janela.blit(imagem_fundo, (0, 0))


     # Painel superior
    pygame.draw.rect(
       janela,
       (30, 35, 42),
       (20, 15, LARGURA_TELA - 40, 110),
       border_radius=15
)


    # --------------------------------------------------
    # RECEBER EVENTOS E MOVIMENTAR O ROBÔ
    # --------------------------------------------------
    teclas = pygame.key.get_pressed()
    agora = pygame.time.get_ticks()

    if  agora - VELOCIDADE_INICIAL >= VELOCIDADE:

            # Movimentação para a direita
            if teclas[pygame.K_RIGHT]:
              if robo_x < COLUNAS - 1:
                robo_x += 1
                VELOCIDADE_INICIAL = agora
                
             

            # Movimentação para a esquerda
            elif teclas[pygame.K_LEFT]:
              if robo_x > 0:
               robo_x -= 1
               VELOCIDADE_INICIAL = agora
            
            # Movimentação para baixo
            elif teclas[pygame.K_DOWN]:
               if robo_y < LINHAS - 1:
                robo_y += 1
                VELOCIDADE_INICIAL = agora

            # Movimentação para cima
            elif teclas[pygame.K_UP]:
              if robo_y > 0:
                robo_y -= 1
                VELOCIDADE_INICIAL = agora

            # --------------------------------------------------
            # COLETAR O LIXO
            # --------------------------------------------------

            if (
                robo_x == lixo_x
                and robo_y == lixo_y
                and mochila is None
                and lixo_no_chao
            ):
                mensage = f"Você encontrou o lixo: {tipo}"
                mochila = tipo
                mensage_mochila = f"Mochila: {mochila}"
                lixo_no_chao = False

            # --------------------------------------------------
            # DESCARTAR O LIXO
            # --------------------------------------------------

            for posicao, tipo_lixeira in zip(
                lixeiras(), TIPOS_LIXEIRA
            ):

                if (robo_x, robo_y) == posicao:

                    if mochila == tipo_lixeira:
                        mensage = f"Você descartou o lixo na lixeira: {tipo_lixeira}"

                        mochila = None
                        mensage_mochila = "Mochila: vazia"
                        
                        PONTUACAO += PONTOS_POR_DESCARTE
                        mensage_pontuacao = f"Pontuação: {PONTUACAO}"

                        gerar_lixo()

                    elif mochila is not None:
                        mensage = f"Lixeira errada"
                        

    # --------------------------------------------------
    # DESENHAR AS LIXEIRAS
    # --------------------------------------------------

    desenhar_lixeiras()

    # --------------------------------------------------
    # DESENHAR O LIXO
    # --------------------------------------------------

    desenhar_lixo()

    # --------------------------------------------------
    # DESENHAR O ROBÔ
    # --------------------------------------------------

    posicao_x = (
        INICIO_X
        + robo_x * TAMANHO_QUADRADO
        + TAMANHO_QUADRADO // 2
        - LARGURA_ROBO // 2
    )

    posicao_y = (
        INICIO_Y
        + robo_y * TAMANHO_QUADRADO
        + TAMANHO_QUADRADO // 2
        - ALTURA_ROBO // 2
    )

    janela.blit(
        imagem_robo,
        (posicao_x, posicao_y)
    )

    # --------------------------------------------------
    # desenhar margem de janela 
    # --------------------------------------------------
    
    texto = fontes_mesagem.render(
        mensage,
        True,
        (255, 255, 255)
    )
    
    janela.blit(texto, (40, 25))
    
    
    texto = fontes_pontuacao.render(
            mensage_pontuacao,
            True,
            (255, 200, 50)
        )
        
    janela.blit(texto, (40, 60))
    
    texto = fontes_mochila.render(
                mensage_mochila,
                True,
                (255, 255, 255)
            )
            
    janela.blit(texto, (40, 90))
    # --------------------------------------------------
    # ATUALIZAR A TELA
    # --------------------------------------------------

    pygame.display.update()


# ==================================================
# 13. ENCERRAR O PYGAME
# ==================================================

pygame.quit()