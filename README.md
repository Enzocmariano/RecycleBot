# ♻️ RecycleBot

Um jogo educativo desenvolvido em **Python** com **Pygame**, no qual o jogador controla um robô que coleta resíduos e os leva até a lixeira correspondente.

> 🚧 **Projeto em desenvolvimento.** Este é um projeto de aprendizado e uma das minhas primeiras experiências criando um jogo com Pygame.

## 🎮 Funcionalidades

- Movimentação do robô pelas setas do teclado.
- Movimentação contínua ao manter uma tecla pressionada.
- Geração aleatória de resíduos pelo mapa.
- Coleta e transporte de resíduos na mochila.
- Separação em seis categorias: papel, plástico, metal, orgânico, vidro e baterias.
- Verificação do descarte na lixeira correta.
- Pontuação de 10 pontos por descarte correto.
- Cenário e elementos gráficos personalizados.

## 🛠️ Tecnologias

- Python
- Pygame

## 🚀 Como executar

1. Instale o [Python](https://www.python.org/downloads/).
2. Clone este repositório:
   ```bash
   git clone https://github.com/Enzocmariano/RecycleBot.git
   ```
3. Entre na pasta do projeto:
   ```bash
   cd RecycleBot
   ```
4. Instale a dependência:
   ```bash
   pip install -r requirements.txt
   ```
5. Inicie o jogo:
   ```bash
   python inicicial.py
   ```

**Atenção:** a inicialização da janela utiliza `ctypes.windll`, recurso específico do Windows. Portanto, a versão atual foi preparada para execução no Windows.

## 🎯 Controles

| Tecla | Ação |
|---|---|
| ← ↑ → ↓ | Movimentar o robô |
| Manter uma seta pressionada | Continuar se movimentando |

## 📁 Estrutura do projeto

```text
RecycleBot/
├── imagens/
│   ├── robo.png
│   ├── mapa.png
│   ├── lixeira_*.png
│   └── lixo_*.png
├── inicicial.py
├── requirements.txt
├── README.md
└── .gitignore
```

- **imagens/**: imagens utilizadas pelo jogo.
- **inicicial.py**: código principal.
- **requirements.txt**: dependências do projeto.
- **.gitignore**: arquivos e pastas que não devem ser enviados ao Git.

## 🧭 Próximos passos

- Aprimorar a interface e a experiência do jogador.
- Adicionar novas mecânicas e desafios.
- Implementar comandos de programação para controlar o robô.
- Expandir o conteúdo educativo sobre reciclagem.

---

Desenvolvido como projeto de estudo em Python. ♻️
