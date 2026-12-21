<p align="center">
  <img src="assets/banner.jpg" alt="Injustice: Gods Among Us" width="720">
</p>

<h1 align="center">Injustice: Gods Among Us — Nintendo Switch (deko3d) 🇧🇷</h1>

<p align="center"><b>Português</b> · <a href="README.en.md">English</a></p>

<p align="center">Port não oficial, feito no Brasil, de <b>Injustice: Gods Among Us — Ultimate Edition (Xbox 360, Title ID <code>57520829</code>)</b>, rodando nativo no Nintendo Switch por recompilação estática com <b>ReXGlue</b> e o renderizador <b>deko3d do reNut</b> (<code>injustice.nro</code>), compilado com LTO e PGO.</p>

> [!IMPORTANT]
> **Você precisa da sua própria cópia do jogo.** O port não traz os arquivos do jogo: os shaders são montados no seu computador, a partir da sua cópia. O pacote da release inclui o `injustice.nro`, que contém o código do jogo recompilado para o Switch, e o `shaders.patch`, com pequenos trechos dos shaders que não estão nos arquivos do jogo.

> [!NOTE]
> **Testado no macOS, não no Windows:** o `setup` rodou de ponta a ponta no macOS (27 min, 7 etapas, sem erros) e gerou um `deko3d_glsl.bin` idêntico ao já testado no Switch. Os `.exe` de Windows foram compilados no macOS (zig) e **ainda não rodaram num Windows**.

> [!WARNING]
> ## 🐞 Bugs conhecidos na versão 0.0.5
> Testado até agora no **Ryujinx (macOS)** e em um **Nintendo Switch real**. Estes são os problemas que aparecem hoje no Switch:
>
> | | Bug | Como aparece |
> |---|---|---|
> | 🖼️ | **Objetos na frente do que deveria estar na frente deles, em alguns mapas** | A água e o letreiro de rádio foram corrigidos na 0.0.4, mas ainda sobram objetos de cenário na frente de outros (por exemplo, a cela da Arkham). |
> | ⏱️ | **Travadas nos primeiros segundos do jogo e em outros momentos** | O início (≈10 s) roda a ~28–40 fps, com quadros de 2 a 5 s. As travadas do menu e dos logos foram corrigidas na 0.0.2. |
> | ⚫ | **Personagens e pedaços de cenário pretos** | Depois do golpe especial, blocos de entulho aparecem totalmente pretos. Na tela de vitória o personagem pode ficar preto e depois sumir. |
>
> Detalhes, o que já sabemos e como ajudar: [Problemas conhecidos](#problemas-conhecidos).

---

## Índice

1. [Versão do jogo necessária](#versão-do-jogo-necessária)
2. [O que você precisa](#o-que-você-precisa)
3. [Como instalar](#como-instalar)
4. [Pacote do setup e verificação](#pacote-do-setup-e-verificação)
5. [Como abrir no Switch](#como-abrir-no-switch)
6. [Controles](#controles)
7. [Menu no jogo](#menu-no-jogo)
8. [Configuração](#configuração)
9. [Desempenho](#desempenho)
10. [Problemas conhecidos](#problemas-conhecidos)
11. [Como funciona](#como-funciona)
12. [Histórico de versões](#histórico-de-versões)
13. [Agradecimentos](#agradecimentos)
14. [Aviso legal](#aviso-legal)
15. [Licença](#licença)

---

## Versão do jogo necessária

> [!IMPORTANT]
> O port foi feito para **um executável específico**. Outra versão, região ou plataforma tem endereços diferentes e **não funciona**.

| Item | Valor |
|---|---|
| Jogo | *Injustice: Gods Among Us — Ultimate Edition* |
| Plataforma | **Xbox 360**, versão em disco |
| Title ID | `57520829` |
| Executável original | `DCFGame-Retail.pe` (XDK `2.0.21250`) |
| Title Update | **não precisa** (o port usa o executável do disco) |

**Não servem:** as versões de PlayStation 3, Wii U, PC e mobile.

### Confira o seu `default.xex`

| Arquivo | Tamanho | SHA-256 |
|---|---|---|
| `default.xex` | 31.936.512 bytes (30,46 MiB) | `d27ddc5eb709af606b5e046f70a314bda68cdabdd0b46cccf0bff930fc946090` |

MD5: `7addca2fb32975a7ed0e946493d48356`

Para calcular no seu computador:

```powershell
# Windows (PowerShell)
Get-FileHash .\default.xex -Algorithm SHA256
```

```bash
# macOS
shasum -a 256 default.xex
# Linux
sha256sum default.xex
```

Se o resultado for diferente, sua cópia não é a mesma usada no port.

---

## O que você precisa

- Um Nintendo Switch com **Atmosphère** (custom firmware).
- Sua cópia de *Injustice: Gods Among Us* para Xbox 360 **já extraída** em uma pasta. Se você tem uma imagem ISO, extraia antes (por exemplo, com o `extract-xiso`).
- Um computador com **Windows 10 ou 11 (64 bits)**, **Python 3**, cerca de **12 GB livres** (3 GB para os shaders e 8 GB para a cópia do jogo) e algum tempo. O pacote traz os programas auxiliares só para Windows.
- Internet na primeira execução: o `setup` baixa o compilador de shaders da Microsoft (31 MB).
- Cartão SD **exFAT** com cerca de **9 GB livres**. FAT32 não serve: o jogo tem arquivos maiores que 4 GB.

A pasta do jogo precisa ter pelo menos isto:

```
PastaDoJogo/
├── default.xex
├── Asset/
├── Config/
├── Localization/
├── Movies/
└── Sounds/
```

---

## Como instalar

1. Baixe o `injustice-nx-0.0.5.zip` na [página de releases](https://github.com/FelipheStival/injustice-nx/releases) e extraia em uma pasta. Não use o botão "Source code": ele não traz os programas nem o `injustice.nro`.
2. Abra o `setup.bat` (ou rode `python setup.py` no terminal).
3. Arraste a pasta do jogo para a janela e aperte **Enter**.
4. Espere as 7 etapas terminarem:

   | Etapa | O que aparece na janela |
   |---|---|
   | 1/7 | Lendo os shaders do jogo |
   | 2/7 | Preparando os shaders |
   | 3/7 | Compilando os shaders (a etapa mais demorada) |
   | 4/7 | Convertendo para o Switch |
   | 5/7 | Empacotando |
   | 6/7 | Compilando o cache do console (evita travadas) |
   | 7/7 | Montando a pasta do cartão SD |

5. Copie a pasta `sd/switch` para a **raiz do cartão SD**.

O `setup` lê os shaders dos seus arquivos (11.653 no total), converte para o Switch e monta isto:

```
sdmc:/switch/injustice-nx/
├── injustice.nro        <- o port
├── injustice.toml       <- configuração
├── deko3d_glsl.bin      <- shaders, gerados no seu computador
├── deko3d_shaders.bin   <- cache já compilado, gerado no seu computador
└── game/                <- cópia dos arquivos do seu jogo (~7,6 GB)
    ├── default.xex
    ├── Asset/
    └── ...
```

Depois de jogar, o console cria na mesma pasta:

- `user/` com os seus dados salvos;
- `logs/` com os registros, úteis para relatar problemas;
- novos shaders compilados, acrescentados ao `deko3d_shaders.bin`.

> [!TIP]
> Ao atualizar o port, junte as pastas e substitua os arquivos. Não apague a pasta `user/`.

---

### Se algo der errado

A janela mostra qual etapa falhou, e os detalhes ficam em `sd/setup.log`.

| Mensagem | O que fazer |
|---|---|
| `não é a pasta do jogo` | Escolha a pasta que tem `default.xex` e `Asset/`. |
| `não consegui baixar` | Confira a internet e rode o `setup` de novo. |
| `o pacote do setup está incompleto` | Extraia o pacote inteiro outra vez. |

### Opções pelo terminal

```powershell
python setup.py --game D:\Injustice --out D:\saida
```

| Opção | O que faz |
|---|---|
| `--game` | Pasta do jogo extraído (sem ela, o `setup` pergunta). |
| `--out` | Onde montar a pasta do cartão SD (padrão: `sd`, ao lado do `setup.py`). |
| `--no-copy` | Não copia os arquivos do jogo, útil para atualizar só o port. |
| `--jobs` | Quantos processos usar em paralelo. |

---

## Pacote do setup e verificação

```
setup/
├── setup.bat       <- abra este
├── setup.py
├── bin/windows/    <- programas que extraem e convertem os shaders
├── data/           <- injustice.nro, injustice.toml e complementos dos shaders
└── scripts/        <- etapas da conversão
```

O `setup` **não compila o port**: o `injustice.nro` já vem pronto em `data/`. No seu computador são gerados os shaders e a pasta do cartão SD.

Para conferir se o download está íntegro:

| Arquivo | Tamanho | SHA-256 |
|---|---|---|
| `data/injustice.nro` | 199.160.300 bytes | `de503b3081763be00c75cb311b11cb58198818aa3dcc66ee142bc9a665d2dd30` |
| `data/injustice.toml` | 461 bytes | `0a37364264b015d0384f774472b898c34017aa7f761ca4a609a30660e2cf70ff` |
| `bin/windows/XenosRecomp.exe` | 1.398.272 bytes | `70db961152b8f9f2949089e8bd4455f6fb78c3d939fa2c67a856ff8e010dc021` |
| `bin/windows/ue3_shader_scan.exe` | 308.736 bytes | `b9be583579f12c678fdac4a5938df7b885a581b932806d7dff082e65544305d4` |
| `bin/windows/spirv-cross.exe` | 3.359.744 bytes | `e2192e7c4d581d0d7284e6e94a0e4a3a7ed08497c838398ed7e1234ddb68a0f5` |
| `bin/windows/zstd.exe` | 888.320 bytes | `945c0730da9469d4c62f026aecb761adb6be37553031a454567e5db745ccc491` |
| `bin/windows/uam.exe` | 2.447.872 bytes | `a2d754dae2ef460c55b3becce0c78e7ee26b32d7598007a0f37c83e8a1bc4a05` |

---

## Como abrir no Switch

> [!IMPORTANT]
> **O modo applet não funciona** (abrir o Homebrew Menu pelo Álbum): o jogo carrega cerca de 900 MB de uma vez ao iniciar um capítulo da história e precisa dos 4 GB de memória.

1. No menu do Switch, escolha um jogo instalado.
2. Segure **R** enquanto abre o jogo, para entrar no Homebrew Menu em **modo aplicativo**.
3. Escolha **Injustice**.

> [!TIP]
> Para o primeiro teste, prefira o modo **Battles** (luta direta): é o mais leve em memória. O capítulo da história carrega mais dados de uma vez.

---

## Controles

Os botões seguem a **posição** do controle de Xbox 360, e os ícones que aparecem no jogo são os do Xbox.

| Switch | Botão do Xbox 360 |
|---|---|
| Analógico esquerdo / direcional | Analógico esquerdo / direcional |
| `B` (embaixo) | `A` |
| `A` (direita) | `B` |
| `Y` (esquerda) | `X` |
| `X` (em cima) | `Y` |
| `L` / `R` | `LB` / `RB` |
| `ZL` / `ZR` | `LT` / `RT` |
| `+` | `Start` |
| `−` | `Back` |

Se preferir que os botões sigam a **letra** (o `A` do Switch agindo como `A`), acrescente ao `injustice.toml`:

```toml
input_xbox_layout = false
```

---

## Menu no jogo

Segure os dois analógicos apertados (**L3 + R3**) para abrir o menu durante o jogo. `+` fecha.

| Controle | O que faz |
|---|---|
| Cima / Baixo | Escolhe a opção |
| Esquerda / Direita | Muda o valor |
| `L` / `R` | Troca de aba |
| `+` | Fecha o menu |

As opções que mais fazem diferença:

| Opção | Para que serve |
|---|---|
| **Resolução portátil fixa** / **Resolução TV fixa** | Tamanho da imagem 3D (no portátil, a partir de 640x360). Menor é mais rápido; o HUD e o texto continuam nítidos. |
| **Resolução portátil dinâmica** / **Resolução TV dinâmica** | A resolução baixa sozinha enquanto a GPU está ocupada. |
| **Limite de quadros** | De 30 a 60 fps, o do jogo ou sem limite. |
| **Anti-aliasing** e **Ampliação** | Suavização das bordas e como a imagem menor é ampliada para a tela. |
| **Brilho** | Clareia ou escurece os tons médios. |
| **Profundidade tardia** | Deixe **Ligada**: evita que água, letreiros e luzes apareçam por cima dos personagens. |
| **Mapa de movimento** | Deixe **Desligado**: ligado, a tela fica preta nos especiais. |
| **Botões do menu** | Troca o atalho que abre o menu. |

As mudanças são gravadas no `injustice.toml`; as marcadas com `*` só valem depois de reiniciar o jogo. Se o seu `injustice.toml` é de uma versão anterior e não tem a linha abaixo, o atalho é **A + B + X + Y + L + R**. Para usar L3 + R3, acrescente:

```toml
input_menu_combo = "LSTICK+RSTICK"
```

### Captura de quadro (para relatar bugs de imagem)

Vem **desligada**. Para ligar, troque no `injustice.toml`:

```toml
s4ep2_frame_capture = true
s4ep2_capture_combo = true
```

Com o jogo reiniciado, `L` + `R` juntos gravam o próximo quadro na pasta `captures/`, ao lado do `injustice.nro`. O quadro capturado é lento e os arquivos são grandes; volte para `false` depois.

---

## Configuração

O arquivo `injustice.toml` já vem ajustado. Os itens que mais interessam:

| Chave | O que faz |
|---|---|
| `input_xbox_layout` | `true` (padrão): botões por posição. `false`: por letra. |
| `log_level` | Quanto o port registra em `logs/`. Vem em `info`. |
| `renut_memory_report` | Intervalo, em segundos, do relatório de memória no log. Útil para relatar travamentos. |
| `injustice_wmv_ffmpeg` | `1` (padrão): os filmes (logos, fundo do menu, cutscenes) são decodificados pelo FFmpeg. `0`: decodificador original do jogo (lento; congela o menu por ~12 s a cada volta do vídeo). |
| `skip_movies` | Lista de nomes separados por vírgula (ex.: `"MainMenuMovie,OpeningLogos"`): esses filmes não são abertos. Vazio por padrão. |
| `renut_record_after_swap` | `true` (padrão): o renderizador só lê os desenhos de um quadro depois que o jogo termina de montá-lo. Evita os polígonos coloridos na destruição. |

---

## Desempenho

| Onde | Resultado |
|---|---|
| Ryujinx (macOS) | **60 FPS** na abertura, nos menus, na história e em uma luta (Batman x Doomsday). |
| Nintendo Switch real | Em testes. Veja as [travadas inesperadas](#️-travadas-inesperadas). |

O risco conhecido no Switch é a memória.

---

## Problemas conhecidos

> [!WARNING]
> A versão **0.0.5** ainda é de testes. Os problemas abaixo aparecem hoje no Switch real.

### ✅ Corrigido na 0.0.5

- **Tela preta no especial**, com o carro do Batman em uma cor chapada. O port agora pula o mapa de movimento do jogo, que apagava a cena. Em troca, **não há borrão de movimento**.
- **Fumaça branca** que tomava partes da tela depois de explosões e golpes.

### 🖼️ Objetos na frente do que deveria estar na frente deles

**Corrigido na 0.0.4:** o jogo limpa a profundidade logo depois dos objetos opacos e só então desenha a água, os letreiros e as luzes. Esses efeitos passavam por cima dos personagens. Agora a limpeza espera o próximo desenho opaco (`inj_defer_depth_clear`, ligado por padrão e no menu do jogo).

**Ainda acontece** em alguns mapas, com objetos opacos (por exemplo, uma estrutura de aço na frente de uma coluna na cela da Arkham). **Causa ainda não investigada.** Anote o mapa ao relatar.

### ⏱️ Travadas nos primeiros segundos do jogo e em outros momentos

**Corrigido na 0.0.2:** o fundo animado do menu congelava o jogo por ~12 s a cada volta (37 s) e os logos travavam por vários segundos. A causa era o decodificador de vídeo original, que roda em código do jogo na CPU. Agora o FFmpeg decodifica os filmes: o menu fica em 60 fps.

**Ainda acontece:** os primeiros ~10 s depois de abrir o jogo rodam a ~28–40 fps, com quadros de 2 a 5 s. **Causa ainda não investigada.** As cutscenes (`DC*.wmv`) usam o mesmo caminho do FFmpeg, mas **ainda não foram testadas** no Switch.

### ⚫ Personagens e pedaços de cenário pretos

Depois do golpe especial, grandes blocos de entulho aparecem totalmente pretos. Na tela de vitória o personagem pode ficar preto e depois invisível. **Causa ainda não investigada.** Não há aviso de falta de memória de textura nos logs.

> [!TIP]
> **Como ajudar:** se você encontrar um desses bugs, anote o **mapa**, o **personagem** e o **momento**, e abra uma [issue](https://github.com/FelipheStival/injustice-nx/issues) com a pasta `logs/` e o arquivo `rex_crash.log` (se existir). Uma foto ou vídeo da tela ajuda muito.

### Outros pontos

- O `setup` já compila parte dos shaders no seu computador. Os que faltam são compilados pelo console na primeira vez que aparecem, com travadas curtas, e ficam salvos no cartão SD.
- Memória: o capítulo da história carrega cerca de 900 MB de uma vez.

---

## Como funciona

1. O gerador de código do ReXGlue converte o executável PowerPC do Xbox 360 em C++.
2. Os passes de otimização reescrevem esse C++ (registradores em variáveis locais, escritas redundantes removidas).
3. Os ganchos do renderizador reNut substituem as chamadas Direct3D do jogo por deko3d.
4. Os shaders do jogo (11.653, lidos dos pacotes `.xxx`, que usam compressão LZO1X) são traduzidos para o formato do Switch.
5. O devkitA64 compila tudo para ARM64, com LTO e PGO treinado no próprio jogo.

---

## Histórico de versões

| Versão | O que mudou |
|---|---|
| **0.0.5** | Corrigidos: **tela preta no especial** (sem borrão de movimento em troca) e **fumaça branca** após explosões e golpes. O `setup` compila 1.085 variantes de shader a mais. Veja o [`CHANGELOG.md`](CHANGELOG.md). |
| **0.0.4** | Corrigido: efeitos translúcidos (água da Atlântida, letreiro de rádio e luz de Gotham) apareciam por cima dos personagens. Novo menu no jogo (L3+R3) com resoluções mais baixas no portátil; ícone com a capa da Ultimate Edition. Veja o [`CHANGELOG.md`](CHANGELOG.md). |
| **0.0.3** | O ícone do `injustice.nro` no menu do Switch agora é a capa de *Injustice: Gods Among Us*. Nada mudou no jogo. Veja o [`CHANGELOG.md`](CHANGELOG.md). |
| **0.0.2** | Corrigidos os **shaders coloridos** na destruição de cenários (o renderizador espera o jogo terminar o quadro) e as **travadas do menu e dos logos** (filmes pelo FFmpeg). Log do jogo enviado em rede pelo `nxlink -s`. Novos bugs listados: personagens e entulho pretos. Veja o [`CHANGELOG.md`](CHANGELOG.md). |
| **0.0.1** | Primeira versão: roda no Ryujinx (abertura, menus, história e luta) e em um Switch real (com os bugs listados acima). `setup` com 7 etapas que extrai e converte os shaders. Veja o [`CHANGELOG.md`](CHANGELOG.md). |

---

## Agradecimentos

Este port só existe por causa do **reNut**. Obrigado!

- [**reNut**](https://github.com/masterspike52/reNut), de masterspike52 e equipe: o renderizador Direct3D.
- [**renut_nx_ultimate_base**](https://github.com/ChanseyIsTheBest/renut_nx_ultimate_base), de ChanseyIsTheBest: a base deste port, com o renderizador deko3d e as correções reunidas de muitos ports.
- [**ReXGlue SDK**](https://github.com/rexglue/rexglue-sdk), de Tom Clay, com partes do [**Xenia**](https://xenia.jp): a recompilação estática.
- [**XenosRecomp**](https://github.com/hedge-dev/XenosRecomp), de hedge-dev e colaboradores: a tradução dos shaders.
- [**nfsmw-nx**](https://github.com/StevensND/nfsmw-nx), de StevensND: a camada do Switch e o método de PGO.
- O port do **Chaves Kart** ([chaves-kart-nx](https://github.com/FelipheStival/chaves-kart-nx)), de onde este port partiu.
- **plume**, **deko3d**, **uam**, **libnx** e **devkitPro**.

A lista completa, com todos os ports que contribuíram para a base, está em [`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md).

---

## Aviso legal

Projeto de fãs, **gratuito**, sem afiliação nem endosso da Warner Bros. Interactive Entertainment, da NetherRealm Studios, da DC, da Microsoft ou da Nintendo. Todas as marcas e personagens pertencem aos seus donos. A imagem do topo é arte do jogo original.

Rodar homebrew exige custom firmware, e um console modificado pode ser banido se usado online. Use por sua conta e risco.

---

## Licença

GPL-3.0 para o código do port ([`LICENSE`](LICENSE)). O SDK é BSD-3-Clause e o XenosRecomp é MIT. O reNut não tem arquivo de licença. Veja [`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md).
