---
tipo: atividade de curso
periodo: 2026
formato: 4 desafios de análise de firmware e 5 de conhecimento em IoT
---

# CTF de atividade: firmware IoT (IoTGoat)

![tipo](https://img.shields.io/badge/tipo-atividade-blue)
![desafios](https://img.shields.io/badge/desafios-4_%2B_5-green)
![alvo](https://img.shields.io/badge/alvo-IoTGoat_(OWASP)-orange)

CTF de hardware hacking sobre o IoTGoat, firmware vulnerável do OWASP baseado em OpenWrt, entregue como imagem de disco VMware (`.vmdk`). Os 4 primeiros desafios pedem achados dentro da imagem, e os 5 últimos são de conhecimento em IoT.

> **Aviso:** o que foi omitido de propósito aparece em *itálico entre colchetes*, como *[flag omitida]*.

## Como abri a imagem sem montar o disco

<details>
<summary>Passo a passo</summary>

1. O `.vmdk` é do tipo monolithicSparse e começa com o magic `KDMV`. O script [`vmdk2raw.py`](ferramentas/vmdk2raw.py) lê o header, percorre o grain directory e as grain tables e remonta a imagem raw.
2. A tabela de partições (MBR) tem duas partições Linux. A segunda começa com o magic `hsqs`, ou seja, SquashFS.
3. O tamanho do SquashFS vem do campo `bytes_used` do header. A compressão era XZ, e recortei a partição desse tamanho.
4. Com a biblioteca Python `PySquashfsImage` listei e li os arquivos do sistema, sem extrair a imagem.

</details>

## Resumo

| # | Desafio | Categoria | Onde olhei |
|---|---|---|---|
| 1 | [Interface de rede](#1-interface-de-rede) | `firmware` `rede` | `/etc/config/network` |
| 2 | [SSID da rede wireless](#2-ssid-da-rede-wireless) | `firmware` `wifi` | `/etc/config/wireless` |
| 3 | [Caminho do backdoor](#3-caminho-do-backdoor) | `firmware` `persistência` | `/etc/init.d/` e `/etc/rc.local` |
| 4 | [Mensagem do backdoor](#4-mensagem-do-backdoor) | `engenharia reversa` | `strings` no binário |
| 5 a 9 | [Conhecimento em IoT](#5-a-9-conhecimento-em-iot) | `teoria` | — |

## 1. Interface de rede

`firmware` `rede` · arquivo: a imagem `.vmdk`

**O que foi pedido:** o nome da interface de rede que recebeu IP.

**Escopo da busca:** a configuração de rede do sistema.

**Ferramentas:** `PySquashfsImage`

<details>
<summary>Como resolvi</summary>

1. Li `/etc/config/network`.
2. A interface `lan` era uma bridge sobre a interface física, com endereçamento por DHCP.
3. No OpenWrt, uma interface em bridge gera o dispositivo `br-lan`, e é ele que recebe o IP. A interface física é só um membro da bridge.

</details>

**Resultado:** o nome de um dispositivo de rede. *[flag omitida]*

## 2. SSID da rede wireless

`firmware` `wifi` · arquivo: a imagem `.vmdk`

**O que foi pedido:** o SSID da rede wireless.

**Escopo da busca:** a configuração de wireless e, para ter certeza, o filesystem inteiro.

**Ferramentas:** `PySquashfsImage`

<details>
<summary>Como resolvi</summary>

1. Li `/etc/config/wireless` e achei a opção `ssid`.
2. Varri todo o filesystem para confirmar que só existia um SSID.
3. A flag trocava o espaço por sublinhado.

</details>

**Resultado:** o nome da rede. *[flag omitida]*

## 3. Caminho do backdoor

`firmware` `persistência` · arquivo: a imagem `.vmdk`

**O que foi pedido:** o caminho completo do binário do backdoor.

**Escopo da busca:** os scripts de inicialização do sistema.

**Ferramentas:** `PySquashfsImage`

<details>
<summary>Como resolvi</summary>

1. Em `/etc/init.d/` havia um serviço com nome suspeito, que define o programa que ele inicia.
2. Em `/etc/rc.local`, o backdoor sobe no boot, em segundo plano. Também subia um telnet numa porta alta.
3. Persistência em boot e serviço extra aberto são os dois primeiros pontos que um auditor de firmware procura.

</details>

**Resultado:** um caminho de arquivo. *[flag omitida]*

## 4. Mensagem do backdoor

`engenharia reversa` · arquivo: o binário extraído do firmware

**O que foi pedido:** a mensagem que aparece quando o backdoor é executado.

**Escopo da busca:** as strings do binário, sem executá-lo.

**Ferramentas:** `strings`

<details>
<summary>Como resolvi</summary>

1. Rodei `strings` no binário ELF e achei a mensagem de boas-vindas.
2. Conferi byte a byte: quantidade de asteriscos de cada lado e tipo de aspa. A flag pedia a string exata.
3. Os espaços viraram sublinhado e os colchetes ficaram.

</details>

**Resultado:** uma mensagem com asteriscos nas pontas. *[flag omitida]*

## 5 a 9. Conhecimento em IoT

Perguntas sobre protocolos leves de mensageria entre dispositivos e a internet, a botnet de DDoS de 2016 feita com dispositivos IoT, o malware que atacou centrífugas industriais, o hardware que captura teclas entre teclado e PC e o nome da firmware vulnerável usada no CTF. *[respostas omitidas]*

## O que levo disso

- Firmware é só um sistema de arquivos. Entender o formato (VMDK, MBR, SquashFS) permite chegar nos arquivos sem depender de ferramenta pronta.
- Onde procurar em IoT embarcado: `/etc/config`, `/etc/init.d`, `rc.local` e `strings` nos binários.
- Em flag de string exata, qualquer diferença de caractere invalida. Conferir byte a byte evita tentativa perdida.
