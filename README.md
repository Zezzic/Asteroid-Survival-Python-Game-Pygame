[![Typing SVG](https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=45&pause=1000&color=07EAF7&background=59575A&center=true&vCenter=true&width=1100&height=100&lines=Asteroid+Survival;Jogo+feito+em+Python;Pygame)](https://git.io/typing-svg)

![Status](https://img.shields.io/badge/status-Finalizado-green)
![Tipo](https://img.shields.io/badge/tipo-Projeto%20Acadêmico-blue)
![Linguagem](https://img.shields.io/badge/linguagem-Python-yellow)
![Biblioteca](https://img.shields.io/badge/biblioteca-Pygame-orange)

Projeto acadêmico desenvolvido pela equipe para treino de lógica com Python. O jogo foi inspirado no famoso jogo chamado "Space Invaders", porém bem mais simples. O jogo consiste em pilotar uma nave espacial desviando de asteroides que caem em velocidade crescente. O jogador possui 3 vidas, acumula pontos por tempo de sobrevivência e enfrenta níveis progressivamente mais difíceis.

<img width="796" height="597" alt="image" src="https://github.com/user-attachments/assets/7623e179-e88e-4628-a0e5-6d302fa4a731" />

---

## Sobre o Jogo

O **Asteroid Survival** é um jogo 2D de desviar obstáculos desenvolvido com a biblioteca Pygame. A nave é controlada pelo teclado e deve sobreviver o maior tempo possível enquanto asteroides de tamanhos e velocidades variadas caem pela tela. A cada 15 pontos o nível aumenta, tornando os asteroides mais rápidos e frequentes.

---

## Funcionalidades

- **Game loop completo:** estrutura com processamento de eventos, atualização de lógica e renderização — exatamente como ensinado em aula
- **Movimento com física:** a nave tem aceleração, velocidade máxima e atrito — ela desacelera ao soltar a tecla
- **Asteroides procedurais:** cada asteroide tem formato irregular único, tamanho, velocidade e rotação aleatórios
- **Sistema de vidas:** 3 vidas representadas por corações em pixel art
- **Invulnerabilidade temporária:** ao ser atingida a nave pisca por 2 segundos antes de poder ser atingida novamente
- **Explosão de partículas:** efeito visual de faíscas coloridas ao tomar dano
- **Fundo animado:** estrelas se movendo em paralaxe criando sensação de movimento
- **Sistema de níveis:** dificuldade aumenta automaticamente a cada 15 pontos
- **Barra de progresso:** mostra quanto falta para o próximo nível
- **Recorde da sessão:** salva a maior pontuação enquanto o programa estiver aberto
- **Máquina de estados:** tela de início, jogo e game over bem separados

---

## Controles

| Tecla | Ação |
| :--- | :--- |
| `A` | Mover para a esquerda |
| `D` | Mover para a direita |
| `W` | Mover para cima |
| `S` | Mover para baixo |
| `Enter` | Iniciar / Reiniciar o jogo |
| `ESC` | Pausar / Voltar ao menu |

---

## Estrutura do Projeto

AsteroidSurvival/
├── main.py          # código principal do jogo
├── nave.png         # sprite da nave espacial
├── coracao.png      # sprite do coração (vidas)
└── README.md

---

## Requisitos

| Requisito | Versão |
| :--- | :--- |
| Python | 3.11 (recomendado) |
| Pygame | 2.6.1 |

> ⚠️ **Atenção:** Python 3.14 ainda não têm suporte oficial do Pygame. Use Python 3.11.

---

## Como Executar

**1. Baixe os arquivos do repositório**

Clique em **Code → Download ZIP**, extraia a pasta no seu computador.

**2. Abra o PyCharm e crie um novo projeto com Python 3.11**
- File → New Project
- Em "Python version" selecione **Python 3.11**
- Clique em Create

**3. Copie os arquivos para dentro do projeto**

Coloque os três arquivos na pasta do projeto:

PythonProject/
├── main.py
├── nave.png
└── coracao.png

**4. Instale o Pygame pelo terminal do PyCharm**
```bash
pip install pygame
```

**5. Rode o jogo**

Abra o `main.py` e clique no botão **▶** no canto superior direito ou pressione `Shift + F10`.

---

## Lógica do Jogo

### Sistema de Pontuação

| Evento | Efeito |
| :--- | :--- |
| Sobreviver 1 segundo | +1 ponto |
| Acumular 15 pontos | Sobe de nível |
| Colidir com asteroide | -1 vida + invulnerabilidade de 2s |
| Perder 3 vidas | Game Over |

### Dificuldade por Nível

| Nível | Intervalo entre asteroides | Velocidade base |
| :--- | :--- | :--- |
| 1 | 85 frames | 2.4 |
| 3 | 75 frames | 3.2 |
| 5 | 65 frames | 4.0 |
| 10 | 40 frames | 6.0 |

## Equipe do Projeto

| Nome | RM | Responsabilidade |
| :--- | :--- | :--- |
| Diego Candido Stoianof | 570748 | Desenvolvimento |
| Felipe Moreira Mendes | 570807 | Desenvolvimento |
| Lucas Zezzi Custódio | 571161 | Desenvolvimento |
| Romulo Mendes Sousa | 570620 | Desenvolvimento |
