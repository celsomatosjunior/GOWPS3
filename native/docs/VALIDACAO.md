# Validação: o que foi testado e o que falta

**Atualizado em 11/12/2026.** Testes do computador de desenvolvimento (Ryzen 9 5950X, RX 9070 XT). Os números de
desempenho estão em [ESTADO_ATUAL.md](ESTADO_ATUAL.md); como medimos, em [MEDICOES.md](MEDICOES.md).

| Área | O que foi testado | Quantas vezes / quanto tempo | Versão | O que falta |
|---|---|---|---|---|
| Inicialização | boots em série até o menu e a fase | 200/200 sem travar (17/11); 30 boots a cada integração (desde 26/11); 40 boots com as listas EDGE em 3 SPUs (25/11) | versões da época de cada integração | a travada rara do primeiro zero do flag do RsxSync segue aberta (1 em ~400) |
| Menu e vídeos | abertura com narração em português, vídeos (pular com X), menu, Novo Jogo, escolha de dificuldade | em todas as rodadas de benchmark (centenas desde 09/12) | padrão de cada data | o diálogo de escolha de save do sistema não é desenhado |
| Fase inicial (Poseidon) | combate e progressão até a Tumba de Ares | testes de 1.200 s a cada integração; 12 combates de 600 s (15/11); combates de 420 e 600 s (20/11) | padrão de cada data | — |
| Gaia, início | Novo Jogo até o combate (God e Titan) | 3 conferências por cenário novo; séries de 16 pares (10–11/12) | est10 e variantes | — |
| Gaia, horda | combate com dezenas de inimigos (save congelado) | séries de 16 pares desde 09/12 | est10 e variantes | — |
| Saves | carregar o autosave, salvar no ponto de save, continuar depois de morrer, reabrir | 18/11, 21/11, 25/11 (com cópias dos saves do RPCS3) e a cada integração | padrão de cada data | — |
| Controles | controle (Switch 2 Pro via Steam Input, XInput) e roteiros pelo `PAD_FILE` (botões e, desde 10/12, analógico) | uso contínuo nos roteiros | — | — |
| Áudio | narração e sons ouvidos durante o uso | sem teste específico | — | teste dedicado |
| Imagem | capturas a cada 10 s nas rodadas de benchmark; sombra dos núcleos nativos (0 diferenças) | todas as rodadas | — | a sombra de borda reta no chão (comparar com o RPCS3) |
| Estabilidade | testes de 1.200 s; caçadas de travadas (centenas de boots e cenas) | 15–20/11 e a cada integração | — | duas quedas Vulkan do RSX (24/11) sem causa |
| Instalação limpa | compilar e rodar a partir do repositório numa cópia limpa (`instala18`, `limpo15`) | 17/11, 18/11, 21/11, 02/12 | — | conferência de ponta a ponta numa máquina de terceiros; geradores que faltam ([REPRODUTIBILIDADE.md](REPRODUTIBILIDADE.md)) |
| **Campanha depois da Tumba de Ares** | **nunca testada** | — | — | suspensa (11/12/2026) até chegarem saves novos |
