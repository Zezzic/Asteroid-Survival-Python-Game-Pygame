import pygame
import sys
import random
import math

pygame.init()

LARGURA = 800
ALTURA  = 600
tela = pygame.display.set_mode((LARGURA, ALTURA))
pygame.display.set_caption("Asteroid Survival")


PRETO      = (0,   0,   0)
BRANCO     = (255, 255, 255)
AZUL_ESC   = (10,  10,  35)
AZUL_CLR   = (80,  160, 255)
CIANO      = (0,   220, 255)
LARANJA    = (255, 160,  30)
VERMELHO   = (220,  50,  50)
VERDE      = (80,  220, 100)
CINZA      = (140, 140, 160)
AMARELO    = (255, 230,  60)
ROXO       = (160,  80, 255)


fonte_grande  = pygame.font.SysFont("consolas", 48, bold=True)
fonte_media   = pygame.font.SysFont("consolas", 28)
fonte_pequena = pygame.font.SysFont("consolas", 20)


clock = pygame.time.Clock()
FPS = 100


nave_img_original = pygame.image.load("nave.png").convert_alpha()
nave_img = pygame.transform.scale(nave_img_original, (60, 60))
coracao_img_original = pygame.image.load("coracao.png").convert_alpha()
coracao_img = pygame.transform.scale(coracao_img_original, (28, 28))


def desenhar_estrelas(superficie, estrelas):
    for (x, y, brilho, velocidade) in estrelas:
        cor = (brilho, brilho, brilho)
        pygame.draw.circle(superficie, cor, (int(x), int(y)), 1)

def mover_estrelas(estrelas):
    novas = []
    for (x, y, brilho, vel) in estrelas:
        y += vel
        if y > ALTURA:
            y = 0
            x = random.randint(0, LARGURA)
        novas.append((x, y, brilho, vel))
    return novas

def criar_estrelas(n=120):
    estrelas = []
    for _ in range(n):
        x   = random.randint(0, LARGURA)
        y   = random.randint(0, ALTURA)
        bri = random.randint(60, 200)
        vel = random.uniform(0.3, 1.5)
        estrelas.append((x, y, bri, vel))
    return estrelas

def desenhar_nave(superficie, x, y, invulneravel, tick):
    if invulneravel and (tick // 4) % 2 == 0:
        return

    rect = nave_img.get_rect(center=(x, y))
    superficie.blit(nave_img, rect)

def desenhar_asteroide(superficie, ast):
    x, y, raio, angulo, pontos_rel, cor = ast[0], ast[1], ast[2], ast[3], ast[4], ast[5]
    pontos = []
    for (px, py) in pontos_rel:
        rx = px * math.cos(angulo) - py * math.sin(angulo)
        ry = px * math.sin(angulo) + py * math.cos(angulo)
        pontos.append((x + rx, y + ry))
    pygame.draw.polygon(superficie, cor, pontos)
    pygame.draw.polygon(superficie, CINZA, pontos, 2)

def criar_asteroide(velocidade_base=3):
    raio   = random.randint(18, 42)
    x      = random.randint(raio, LARGURA - raio)
    y      = -raio
    vel_y  = random.uniform(velocidade_base, velocidade_base + 2.5)
    vel_x  = random.uniform(-1.2, 1.2)
    rot    = random.uniform(0.01, 0.04) * random.choice([-1, 1])
    n_pts  = random.randint(7, 11)
    pontos_rel = []
    for i in range(n_pts):
        angulo = 2 * math.pi * i / n_pts
        dist   = raio * random.uniform(0.75, 1.25)
        pontos_rel.append((dist * math.cos(angulo), dist * math.sin(angulo)))
    cor = random.choice([CINZA, (100,90,80), (120,110,90), (80,80,90)])
    return [x, y, raio, 0.0, pontos_rel, cor, vel_y, vel_x, rot]

def desenhar_particula(superficie, part):
    x, y, vx, vy, vida, cor = part
    alpha = max(0, int(255 * vida / 30))
    raio  = max(1, int(vida / 6))
    s = pygame.Surface((raio*2+2, raio*2+2), pygame.SRCALPHA)
    pygame.draw.circle(s, (*cor, alpha), (raio+1, raio+1), raio)
    superficie.blit(s, (int(x)-raio-1, int(y)-raio-1))

def criar_explosao(x, y):
    particulas = []
    for _ in range(30):
        angulo = random.uniform(0, 2 * math.pi)
        vel    = random.uniform(1, 5)
        vx     = math.cos(angulo) * vel
        vy     = math.sin(angulo) * vel
        vida   = random.randint(15, 30)
        cor    = random.choice([LARANJA, AMARELO, VERMELHO, BRANCO])
        particulas.append([x, y, vx, vy, vida, cor])
    return particulas

def tela_inicio(superficie, estrelas, tick):
    superficie.fill(AZUL_ESC)
    desenhar_estrelas(superficie, estrelas)

    titulo = fonte_grande.render("Asteroid Survival", True, CIANO)
    sombra = fonte_grande.render("Asteroid Survival", True, (0, 80, 120))
    superficie.blit(sombra, (LARGURA//2 - titulo.get_width()//2 + 3, 163))
    superficie.blit(titulo, (LARGURA//2 - titulo.get_width()//2, 160))

    desenhar_nave(superficie, LARGURA//2, 300, False, tick)

    inst = [
        " A D — mover",
        " W — acelerar",
        " S — frear",
    ]
    for i, txt in enumerate(inst):
        surf = fonte_pequena.render(txt, True, BRANCO)
        superficie.blit(surf, (LARGURA//2 - surf.get_width()//2, 380 + i * 28))

    pisca = (tick // 30) % 2 == 0
    if pisca:
        ini = fonte_media.render("[ PRESSIONE ENTER PARA JOGAR ]", True, AMARELO)
        superficie.blit(ini, (LARGURA//2 - ini.get_width()//2, 480))

    pygame.display.flip()

def tela_game_over(superficie, estrelas, pontuacao, recorde, tick):
    superficie.fill(AZUL_ESC)
    desenhar_estrelas(superficie, estrelas)

    go  = fonte_grande.render("GAME  OVER", True, VERMELHO)
    superficie.blit(go, (LARGURA//2 - go.get_width()//2, 160))

    pts = fonte_media.render(f"Pontuação: {pontuacao}", True, BRANCO)
    superficie.blit(pts, (LARGURA//2 - pts.get_width()//2, 260))

    rec = fonte_media.render(f"Recorde:   {recorde}", True, AMARELO)
    superficie.blit(rec, (LARGURA//2 - rec.get_width()//2, 300))

    pisca = (tick // 30) % 2 == 0
    if pisca:
        ini = fonte_media.render("[ ENTER = jogar de novo   ESC = sair ]", True, CIANO)
        superficie.blit(ini, (LARGURA//2 - ini.get_width()//2, 400))

    pygame.display.flip()



def jogar(estrelas, recorde):
    nave_x     = LARGURA // 2
    nave_y     = ALTURA - 80
    nave_vel_x = 0
    nave_vel_y = 0
    VEL_MAX    = 6
    ACEL       = 0.5
    ATRITO     = 0.85

    pontuacao      = 0
    nivel          = 1
    tick           = 0
    intervalo_ast  = 10
    proximo_ast    = 0
    invulneravel   = 90

    asteroides  = []
    particulas  = []
    vidas       = 3

    rodando = True

    while rodando:
        clock.tick(FPS)
        tick += 1
        pontuacao = tick // FPS

        nivel = 1 + pontuacao // 15
        intervalo_ast = max(30, 90 - nivel * 5)

        if invulneravel > 0:
            invulneravel -= 1

        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_ESCAPE:
                    return pontuacao

        teclas = pygame.key.get_pressed()

        if teclas[pygame.K_a]:
            nave_vel_x -= ACEL
        if teclas[pygame.K_d]:
            nave_vel_x += ACEL
        if teclas[pygame.K_w]:
            nave_vel_y -= ACEL
        if teclas[pygame.K_s]:
            nave_vel_y += ACEL


        nave_vel_x = max(-VEL_MAX, min(VEL_MAX, nave_vel_x))
        nave_vel_y = max(-VEL_MAX, min(VEL_MAX, nave_vel_y))
        nave_vel_x *= ATRITO
        nave_vel_y *= ATRITO

        nave_x += nave_vel_x
        nave_y += nave_vel_y

        nave_x = max(25, min(LARGURA - 25, nave_x))
        nave_y = max(30, min(ALTURA  - 30, nave_y))

        proximo_ast -= 1
        if proximo_ast <= 0:
            asteroides.append(criar_asteroide(2 + nivel * 0.4))
            proximo_ast = max(20, intervalo_ast - random.randint(0, 15))

        novos_ast = []
        for ast in asteroides:
            ast[0] += ast[7]   # vel_x
            ast[1] += ast[6]   # vel_y
            ast[3] += ast[8]   # rot
            if ast[0] - ast[2] < 0 or ast[0] + ast[2] > LARGURA:
                ast[7] *= -1
            if ast[1] - ast[2] < ALTURA + 80:
                novos_ast.append(ast)
        asteroides = novos_ast

        if invulneravel == 0:
            for ast in asteroides:
                dx = nave_x - ast[0]
                dy = nave_y - ast[1]
                dist = math.hypot(dx, dy)
                if dist < ast[2] + 16:
                    particulas += criar_explosao(nave_x, nave_y)
                    vidas -= 1
                    invulneravel = 120
                    asteroides.remove(ast)
                    if vidas <= 0:
                        rodando = False
                    break

        novas_part = []
        for p in particulas:
            p[0] += p[2]
            p[1] += p[3]
            p[4] -= 1
            if p[4] > 0:
                novas_part.append(p)
        particulas = novas_part


        tela.fill(AZUL_ESC)
        desenhar_estrelas(tela, estrelas)

        for ast in asteroides:
            desenhar_asteroide(tela, ast)

        for p in particulas:
            desenhar_particula(tela, p)

        desenhar_nave(tela, int(nave_x), int(nave_y), invulneravel > 0, tick)

        pts_surf = fonte_media.render(f"Pontos: {pontuacao:04d}", True, BRANCO)
        tela.blit(pts_surf, (10, 10))

        niv_surf = fonte_pequena.render(f"Nível {nivel}", True, CIANO)
        tela.blit(niv_surf, (10, 44))

        rec_surf = fonte_pequena.render(f"Recorde: {recorde}", True, AMARELO)
        tela.blit(rec_surf, (LARGURA - rec_surf.get_width() - 10, 10))

        for i in range(vidas):
            tela.blit(coracao_img, (LARGURA - 34 - i * 32, 36))

        barra_larg = int((pontuacao % 15) / 15 * 200)
        pygame.draw.rect(tela, (40, 40, 80), (10, ALTURA - 18, 200, 10), border_radius=5)
        pygame.draw.rect(tela, ROXO,         (10, ALTURA - 18, barra_larg, 10), border_radius=5)
        prox_surf = fonte_pequena.render("Próximo Nível", True, CINZA)
        tela.blit(prox_surf, (215, ALTURA - 20))

        pygame.display.flip()
        estrelas = mover_estrelas(estrelas)

    return pontuacao



def main():
    estrelas = criar_estrelas(150)
    recorde  = 0
    estado   = "inicio"
    tick     = 0
    pontuacao_final = 0

    while True:
        tick += 1
        estrelas = mover_estrelas(estrelas)

        if estado == "inicio":
            tela_inicio(tela, estrelas, tick)
            for evento in pygame.event.get():
                if evento.type == pygame.QUIT:
                    pygame.quit(); sys.exit()
                if evento.type == pygame.KEYDOWN:
                    if evento.key == pygame.K_RETURN:
                        estado = "jogo"
                    if evento.key == pygame.K_ESCAPE:
                        pygame.quit(); sys.exit()
            clock.tick(FPS)

        elif estado == "jogo":
            pontuacao_final = jogar(estrelas, recorde)
            if pontuacao_final > recorde:
                recorde = pontuacao_final
            estado = "gameover"
            tick   = 0

        elif estado == "gameover":
            tela_game_over(tela, estrelas, pontuacao_final, recorde, tick)
            for evento in pygame.event.get():
                if evento.type == pygame.QUIT:
                    pygame.quit(); sys.exit()
                if evento.type == pygame.KEYDOWN:
                    if evento.key == pygame.K_RETURN:
                        estado = "jogo"
                    if evento.key == pygame.K_ESCAPE:
                        pygame.quit(); sys.exit()
            clock.tick(FPS)

if __name__ == "__main__":
    main()