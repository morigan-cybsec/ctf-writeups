---
tipo: prova
periodo: 2026, 2º semestre
formato: individual, 15 desafios em 2 dias
---

# CTF de prova: 15 desafios (2º semestre de 2026)

![tipo](https://img.shields.io/badge/tipo-prova_individual-blue)
![desafios](https://img.shields.io/badge/desafios-15-green)
![ambiente](https://img.shields.io/badge/ambiente-Ubuntu_%2B_WSL_2-orange)

Resolvi tudo num Ubuntu sobre WSL 2, no Windows. Os arquivos dos desafios não estão no repo, então os comandos servem para entender o método, não para repetir o desafio. Flags, textos cifrados e valores que são resposta ficam fora.

> **Aviso:** o que foi omitido de propósito aparece em *itálico entre colchetes*, como *[flag omitida]*.


## Resumo

| # | Desafio | Categoria | Ferramentas |
|---|---|---|---|
| 1 | [A Carta do General](#1-a-carta-do-general) | `cripto clássica` | `tr` |
| 2 | [Analista Desaparecido](#2-analista-desaparecido) | `esteganografia` | `Python`, `Pillow`, `NumPy` |
| 3 | [O Código do Cofre Virtual](#3-o-código-do-cofre-virtual) | `hash` `senhas` | `wc`, `hashcat`, `rockyou` |
| 4 | [Mistério em Meio aos Pacotes](#4-mistério-em-meio-aos-pacotes) | `rede` `pcap` | `tshark`, `sort`, `uniq` |
| 5 | [Latência de Concessão DHCP](#5-latência-de-concessão-dhcp) | `rede` `pcap` | `tshark` |
| 6 | [O Bilhete da Estação Abandonada](#6-o-bilhete-da-estação-abandonada) | `cripto clássica` | `tr`, `bash` |
| 7 | [Terminal Legado](#7-terminal-legado) | `engenharia reversa` | `file`, `strings`, `grep`, `base64` |
| 8 | [O Código dos Engenheiros](#8-o-código-dos-engenheiros) | `firmware` | `binwalk`, `find`, `bash` |
| 9 | [Firmware Embarcado V5: Fragmentos Invisíveis](#9-firmware-embarcado-v5-fragmentos-invisíveis) | `firmware` | `binwalk`, `grep`, `rev`, `base64` |
| 10 | [Comunicação Ofuscada em Rede](#10-comunicação-ofuscada-em-rede) | `rede` `pcap` | `strings`, `grep`, `xxd` |
| 11 | [Hardware Hacking EEPROM v7: Hex Oculto](#11-hardware-hacking-eeprom-v7-hex-oculto) | `hardware` | `strings`, `grep`, `xxd` |
| 12 | [Sinal Entre as Sombras](#12-sinal-entre-as-sombras) | `wifi` `pcap` | `strings`, `grep` |
| 13 | [Pacotes Múltiplos](#13-pacotes-múltiplos) | `wifi` `pcap` | `Python`, `Scapy`, `tshark`, `wc` |
| 14 | [Shell Secreto](#14-shell-secreto) | `shell` `ofuscação` | `cat`, `bash` |
| 15 | [Hardware Hacking Ruído Hexadecimal](#15-hardware-hacking-ruído-hexadecimal) | `hardware` `uart` | `Python`, `regex` |

## 1. A Carta do General

`cripto clássica` · arquivo: nenhum, o texto cifrado vinha no enunciado. *[dado omitido]*

**O que foi pedido:** Carta interceptada numa "guerra digital", no formato de flag.

**Escopo da busca:** Só o texto cifrado. O prefixo conhecido da flag serve de referência.

**Ferramentas:** `tr`

<details>
<summary>Como resolvi</summary>

1. O formato da flag é conhecido, então comparei o começo do texto cifrado com o começo esperado.
2. A diferença entre as duas letras iniciais era a mesma nas quatro (13 posições), o que indica ROT13.
3. Decodifiquei com `tr` e validei nos dois sentidos: cifrar o prefixo conhecido devolve o cifrado, e cifrar a resposta reproduz a carta inteira.

</details>

**Resultado:** Uma frase curta em inglês. *[flag omitida]*

**Lição:** Quando o formato da flag é conhecido, não precisa de força bruta. A diferença letra a letra entrega o deslocamento.

## 2. Analista Desaparecido

`esteganografia` · arquivo: `flag.png`

**O que foi pedido:** Imagem de um analista desaparecido, "comum" mas com mensagem oculta.

**Escopo da busca:** Todos os pixels da imagem. Primeiro, quantas cores únicas existem.

**Ferramentas:** `Python`, `Pillow`, `NumPy`

<details>
<summary>Como resolvi</summary>

1. Listei as cores únicas com NumPy (`np.unique` com contagem) e vieram só duas, quase idênticas: o fundo e o texto diferiam em 1 nível no canal azul.
2. Pintei de branco todo pixel diferente da cor mais frequente e salvei uma nova imagem.

</details>

**Resultado:** A flag aparecia legível em branco sobre preto. *[flag omitida]*

**Lição:** O olho humano não vê diferença de 1 em 255. Contar cores únicas é o primeiro teste em imagem com suspeita de esteganografia, antes de tentar LSB ou ferramentas pesadas.

## 3. O Código do Cofre Virtual

`hash` `senhas` · arquivo: nenhum, o hash vinha no enunciado. *[dado omitido]*

**O que foi pedido:** Chave de um ex-funcionário guardada como hash, com dicas: inicial maiúscula, substituições leet e um símbolo no fim.

**Escopo da busca:** Um hash de 40 caracteres, mais as dicas sobre o formato da senha.

**Ferramentas:** `wc`, `hashcat`, `rockyou`

<details>
<summary>Como resolvi</summary>

1. Contei os caracteres (40 hexadecimais) e identifiquei SHA1.
2. Rodei `hashcat -m 100 -a 0` com a rockyou.

</details>

**Resultado:** A senha estava na wordlist e batia com todas as dicas do enunciado. *[flag omitida]*

**Lição:** Hash não se reverte. Como a senha era "fácil de lembrar", ataque de dicionário era o caminho certo, e as dicas do enunciado já diziam isso.

## 4. Mistério em Meio aos Pacotes

`rede` `pcap` · arquivo: `pacotes.pcap`

**O que foi pedido:** 100 pacotes TCP para a porta 443, um deles com mensagem camuflada.

**Escopo da busca:** Os 100 pacotes: portas de destino, portas de origem, depois o payload de um só.

**Ferramentas:** `tshark`, `sort`, `uniq`

<details>
<summary>Como resolvi</summary>

1. Confirmei o volume e a porta de destino com `tshark -T fields -e tcp.dstport | sort | uniq -c`.
2. Depois listei as portas de origem.
3. Todas seguiam uma sequência, menos uma.
4. Isolei esse pacote e decodifiquei o payload hexadecimal.

</details>

**Resultado:** Uma expressão curta ligada à análise de pacotes. *[flag omitida]*

**Lição:** Num conjunto gerado por script, a anomalia é o que quebra o padrão. Contar e ordenar campos é mais rápido que abrir pacote por pacote.

## 5. Latência de Concessão DHCP

`rede` `pcap` · arquivo: `pacotes_dhcp.pcap`

**O que foi pedido:** Medir o tempo entre um DHCP Discover e o Offer, com duas casas decimais.

**Escopo da busca:** Só os pacotes DHCP da captura, com o tempo relativo e o tipo de mensagem.

**Ferramentas:** `tshark`

<details>
<summary>Como resolvi</summary>

1. `tshark -Y dhcp -T fields -e frame.time_relative -e dhcp.option.dhcp` lista o tempo e o tipo de mensagem (1 é Discover, 2 é Offer).
2. O Discover era o primeiro pacote da captura, então o tempo relativo do Offer já era a diferença.

</details>

**Resultado:** Um número decimal pequeno, em segundos. *[flag omitida]*

**Lição:** Conferir se o primeiro evento está em zero evita fazer subtração desnecessária.

## 6. O Bilhete da Estação Abandonada

`cripto clássica` · arquivo: nenhum, texto no enunciado. *[dado omitido]*

**O que foi pedido:** Bilhete cifrado com "método rotacional simples".

**Escopo da busca:** As 25 chaves possíveis de uma cifra de César.

**Ferramentas:** `tr`, `bash`

<details>
<summary>Como resolvi</summary>

1. Sem prefixo conhecido, usei força bruta nos 25 deslocamentos de César com um laço `for` e `tr`, e li as 25 saídas.

</details>

**Resultado:** Só um deslocamento dava texto legível, uma expressão em português. *[flag omitida]*

**Lição:** Com 25 chaves possíveis, força bruta é mais rápida que qualquer análise de frequência.

## 7. Terminal Legado

`engenharia reversa` · arquivo: `buffer.exe`

**O que foi pedido:** Script que valida nomes de usuário e se comporta de forma estranha com entrada fora do padrão.

**Escopo da busca:** As strings do executável, sem executá-lo.

**Ferramentas:** `file`, `strings`, `grep`, `base64`

<details>
<summary>Como resolvi</summary>

1. `file` mostrou um executável .NET.
2. Era um script PowerShell empacotado (PS2EXE), então não havia nada para disassemblar: o texto do script está dentro. `strings` com `grep -iE 'Length|FromBase64|function|segredo'` mostrou o gatilho (entrada com mais de 32 caracteres, simulando overflow) e uma string em Base64.

</details>

**Resultado:** O Base64 decodificado veio com o formato da flag levemente fora do padrão, e foi preciso ajustá-lo ao formato `PREFIXO{...}`. *[flag omitida]*

**Lição:** Análise estática basta. Não executei o `.exe`.

## 8. O Código dos Engenheiros

`firmware` · arquivo: `firmware_router_v2.bin`

**O que foi pedido:** Código de recuperação de emergência escondido numa partição de firmware.

**Escopo da busca:** O arquivo inteiro do firmware, em busca de assinaturas de sistema de arquivos.

**Ferramentas:** `binwalk`, `find`, `bash`

<details>
<summary>Como resolvi</summary>

1. `binwalk` apontou um gzip (assinatura `1f 8b`) num offset no meio do arquivo.
2. Extraí o gzip e depois o tar dentro dele, o que remonta a partição raiz, e listei com `find rootfs -type f`.
3. Em `etc/` havia um script com nome de código escondido.

</details>

**Resultado:** O script montava a flag a partir de Base64. *[flag omitida]*

**Lição:** Firmware é um filesystem dentro de um arquivo. A assinatura dos primeiros bytes diz onde cortar.

## 9. Firmware Embarcado V5: Fragmentos Invisíveis

`firmware` · arquivo: `firmware_router_v5.bin`

**O que foi pedido:** Versão nova do firmware, flag dividida em várias páginas HTML.

**Escopo da busca:** As páginas HTML do sistema de arquivos extraído.

**Ferramentas:** `binwalk`, `grep`, `rev`, `base64`

<details>
<summary>Como resolvi</summary>

1. Extraí como no desafio anterior.
2. Em `usr/web/` havia cinco páginas, cada uma com uma variável de texto.
3. Juntei com `grep -rho "'[A-Za-z0-9]*'" rootfs5/usr/web/page*.html`.
4. Cada trecho era um Base64 escrito de trás para frente, então inverti cada um, concatenei na ordem das páginas e decodifiquei.

</details>

**Resultado:** Uma expressão curta sobre firmware. *[flag omitida]*

**Lição:** O erro clássico é decodificar pedaço por pedaço. Base64 só é válido no conjunto inteiro, na ordem certa.

## 10. Comunicação Ofuscada em Rede

`rede` `pcap` · arquivo: `pcap_flag.pcap`

**O que foi pedido:** Tráfego suspeito com mensagem ofuscada no meio de requisições legítimas.

**Escopo da busca:** O texto legível da captura, atrás de um marcador e de uma sequência hexadecimal.

**Ferramentas:** `strings`, `grep`, `xxd`

<details>
<summary>Como resolvi</summary>

1. `strings pcap_flag.pcap | grep -iE 'encoded|^[0-9a-f]{20,}'` achou um marcador (`encoded_data`) e uma sequência hexadecimal longa.
2. Converti de hexadecimal para texto.

</details>

**Resultado:** Uma expressão curta sobre pacote escondido. *[flag omitida]*

**Lição:** Em tráfego HTTP em texto claro, `strings` acha mais rápido do que o Wireshark.

## 11. Hardware Hacking EEPROM v7: Hex Oculto

`hardware` · arquivo: `eeprom_final_dump.bin`

**O que foi pedido:** Dump de memória EEPROM com um código escondido em hexadecimal.

**Escopo da busca:** O texto legível do dump da memória.

**Ferramentas:** `strings`, `grep`, `xxd`

<details>
<summary>Como resolvi</summary>

1. `strings eeprom_final_dump.bin | grep hex_flag` achou o marcador e a sequência.
2. Converti de hexadecimal para texto.

</details>

**Resultado:** Uma expressão curta ligada a hardware e hexadecimal. *[flag omitida]*

**Lição:** Dumps de memória guardam texto legível entre os bytes. `strings` é o primeiro passo.

## 12. Sinal Entre as Sombras

`wifi` `pcap` · arquivo: `802.pcap`

**O que foi pedido:** Captura Wi-Fi num aeroporto com centenas de redes, suspeita de Evil Twin. A rede suspeita tem nome em formato de flag.

**Escopo da busca:** Os nomes de rede (SSID) dos beacon frames.

**Ferramentas:** `strings`, `grep`

<details>
<summary>Como resolvi</summary>

1. Os nomes das redes (SSID) vão em texto puro nos beacon frames. `strings 802.pcap | grep -i PREFIXO` deu três candidatos.
2. Só um tinha a forma de flag, com chaves.
3. Tinha letras minúsculas, e normalizei para o formato exigido.

</details>

**Resultado:** Uma palavra curta. *[flag omitida]*

**Lição:** A pergunta "qual rede é suspeita" virou "qual SSID tem formato de flag". Reduzir a pergunta foi o que resolveu.

## 13. Pacotes Múltiplos

`wifi` `pcap` · arquivo: `gerar_pcap.py`

**O que foi pedido:** Simular redes Wi-Fi com beacons de SSIDs diferentes e mesmo BSSID, e contar quantos pacotes têm o BSSID indicado.

**Escopo da busca:** Todos os pacotes do arquivo gerado, filtrados pelo BSSID.

**Ferramentas:** `Python`, `Scapy`, `tshark`, `wc`

<details>
<summary>Como resolvi</summary>

1. Rodei o script para gerar a captura e contei com `tshark -Y "wlan.bssid==..." | wc -l`.

</details>

**Resultado:** Um número inteiro, o único desafio com resposta numérica. *[flag omitida]*

**Lição:** A contagem vem do filtro, não de ler o script. Conferir pelo `tshark` evita errar por suposição.

## 14. Shell Secreto

`shell` `ofuscação` · arquivo: `flag.sh`

**O que foi pedido:** Script "inofensivo", sem flag explícita nem comentários. A flag é montada na execução.

**Escopo da busca:** O script inteiro, lido antes de ser executado.

**Ferramentas:** `cat`, `bash`

<details>
<summary>Como resolvi</summary>

1. Li o script antes de rodar.
2. Ele combinava `printf` com hexadecimal, Base64, `awk` e `rev`.
3. Executei e li a saída.
4. Aqui eu errei: ajustei a saída à mão e a resposta foi aceita só em parte.

</details>

**Resultado:** Uma frase com palavras em minúscula e uma em maiúscula. *[flag omitida]*

**Lição:** A plataforma diferencia maiúsculas de minúsculas. Se a saída do script já é a flag, não se mexe nela. "Normalizar" a resposta à mão foi o que custou meio ponto.

## 15. Hardware Hacking Ruído Hexadecimal

`hardware` `uart` · arquivo: `uart_dump.log`

**O que foi pedido:** Log de saída serial (UART) com bytes em hexadecimal misturados a ruído.

**Escopo da busca:** Os valores no formato 0xXX do log serial.

**Ferramentas:** `Python`, `regex`

<details>
<summary>Como resolvi</summary>

1. Extraí os valores no formato `0xXX` com regex em Python, converti para bytes e procurei o padrão `PREFIXO{...}` no resultado.

</details>

**Resultado:** Uma palavra curta escrita em leet. *[flag omitida]*

**Lição:** O ruído não precisa ser removido, só ignorado. A busca pelo padrão da flag faz esse trabalho.

## Padrões

| Padrão | Desafios |
|---|---|
| Formato da flag conhecido ajuda a achar a cifra | 1, 12 |
| Contar e ordenar para achar o que destoa | 2, 4 |
| `strings` + `grep` como primeiro passo | 10, 11, 12 |
| Extrair firmware com `binwalk` e ler o sistema de arquivos | 8, 9 |
| Base64 só vale no conjunto, na ordem | 9 |
| Ler antes de executar | 7, 14 |

## O que levo disso

- Reconhecer o padrão pelo formato (40 hexadecimais, assinatura `1f 8b`, SSID com chaves) vale mais que saber usar uma ferramenta.
- Normalizar uma flag à mão é arriscado. Se a plataforma diferencia maiúsculas de minúsculas, a saída do script é a resposta.
- Documentar bem faz parte do trabalho: os prints precisam mostrar identificação, data e hora, em tela cheia.
