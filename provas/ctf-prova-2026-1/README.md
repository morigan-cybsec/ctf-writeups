---
tipo: prova
periodo: 2026, 1º semestre
formato: 15 desafios em 4 dias
---

# CTF de prova: 15 desafios (1º semestre de 2026)

![tipo](https://img.shields.io/badge/tipo-prova-blue)
![desafios](https://img.shields.io/badge/desafios-15-green)
![ambiente](https://img.shields.io/badge/ambiente-Kali_Linux_(VM)-orange)

Quinze desafios em quatro dias, resolvidos no Kali Linux numa máquina virtual. Foi o meu primeiro trabalho prático no Kali. Cada desafio simulava um incidente numa empresa fictícia e pedia uma flag.

Os arquivos dos desafios não estão no repo, então os comandos servem para entender o método, não para repetir o desafio. Flags e valores que são resposta ficam fora.

> **Aviso:** o que foi omitido de propósito aparece em *itálico entre colchetes*, como *[flag omitida]*.

## Como eu abordava cada desafio

1. `file` no artefato antes de qualquer coisa. A extensão mente, o conteúdo não.
2. Olhar a assinatura do conteúdo: só `0-9a-f` é hexadecimal, letras e números com `=` no fim é Base64.
3. Reduzir o volume (`sort`, `uniq`, `grep`) antes de ler qualquer coisa à mão.
4. Decodificar sem executar. Nenhum script do "invasor" foi rodado: extraí a carga e decodifiquei à parte.


## Resumo

| # | Desafio | Categoria | Ferramentas |
|---|---|---|---|
| 1 | [Firewall com script suspeito](#1-firewall-com-script-suspeito) | `forense` `linux` | `file`, `gunzip`, `tar`, `cat` |
| 2 | [Arquivo de texto "code"](#2-arquivo-de-texto-code) | `ofuscação` | `file`, `xxd`, `base64` |
| 3 | [Palavra na linha 33](#3-palavra-na-linha-33) | `linux` `texto` | `sort`, `uniq`, `sed` |
| 4 | [Palavra na linha 100, mas em Base64](#4-palavra-na-linha-100-mas-em-base64) | `ofuscação` `texto` | `file`, `base64`, `sort`, `uniq`, `sed` |
| 5 | [Log de IDS](#5-log-de-ids) | `rede` `pcap` | `tshark`, `Wireshark` |
| 6 | [Criação de usuário suspeita (Windows)](#6-criação-de-usuário-suspeita-windows) | `forense` `windows` | `PowerShell`, `Get-WinEvent` |
| 7 | [Filtro em `passwd`](#7-filtro-em-passwd) | `linux` `regex` | `grep`, `wc` |
| 8 | [Auditoria de regras de firewall](#8-auditoria-de-regras-de-firewall) | `firewall` `texto` | `head`, `grep`, `cut`, `sort`, `paste` |
| 9 | [Processo suspeito no Windows](#9-processo-suspeito-no-windows) | `forense` `windows` | `netstat`, `tasklist` |
| 10 | [Tentativas de login na madrugada](#10-tentativas-de-login-na-madrugada) | `logs` `linux` | `grep`, `head` |
| 11 | [Primeiro host de uma sub-rede](#11-primeiro-host-de-uma-sub-rede) | `redes` `sub-redes` | `cat` |
| 12 | [VLSM em 4 setores](#12-vlsm-em-4-setores) | `redes` `sub-redes` | `ipcalc` |
| 13 | [Ferramenta instalada no servidor](#13-ferramenta-instalada-no-servidor) | `logs` `linux` | `grep`, `dpkg.log` |
| 14 | ["ELF" que era texto](#14-elf-que-era-texto) | `ofuscação` | `file`, `xxd`, `base64` |
| 15 | [Palavra que aparece 50 vezes](#15-palavra-que-aparece-50-vezes) | `texto` `ofuscação` | `base64`, `sort`, `uniq`, `grep` |

## 1. Firewall com script suspeito

`forense` `linux` · arquivo: `FW.tar`

**O que foi pedido:** Achar e interpretar a regra de bloqueio de rede aplicada por um script numa imagem de firewall.

**Escopo da busca:** Os arquivos extraídos da imagem, em especial o script de instalação.

**Ferramentas:** `file`, `gunzip`, `tar`, `cat`

<details>
<summary>Como resolvi</summary>

1. O `unzip` dava erro.
2. O `file` mostrou que era um `.gz` sem extensão, e dentro dele havia um `tar`.
3. Foram duas camadas: `mv fw fw.gz`, `gunzip fw.gz`, `file fw` (tarball) e `tar -xvf fw`.
4. Uma pasta com nome de rootkit tinha um `install.sh`, e a regra de `iptables` com `DROP` na saída estava nele.
5. Se eu tivesse insistido no `unzip`, teria perdido tempo.
6. O erro era o sinal de que o formato era outro.

</details>

**Resultado:** Um número de porta. *[flag omitida]*

## 2. Arquivo de texto "code"

`ofuscação` · arquivo: `code`

**O que foi pedido:** Reconstruir um arquivo ofuscado de uma estação comprometida e obter a flag.

**Escopo da busca:** O conteúdo do arquivo, camada por camada, sem executar nada.

**Ferramentas:** `file`, `xxd`, `base64`

<details>
<summary>Como resolvi</summary>

1. Só dígitos e letras de `a` a `f`: hexadecimal. `xxd -r -p` devolveu um script Bash.
2. O script escondia uma string Base64 dentro de uma variável cercada de lixo, e fatiava só o miolo.
3. Em vez de executá-lo, copiei o Base64 reconstruído e decodifiquei com `base64 -d`.
4. O resultado veio com um caractere trocado em relação ao formato da flag, e corrigi para o formato do portal.

</details>

**Resultado:** Uma palavra. *[flag omitida]*

## 3. Palavra na linha 33

`linux` `texto` · arquivo: `hack.txt`

**O que foi pedido:** Achar a palavra que ocupa a linha 33 depois de remover as repetições.

**Escopo da busca:** O arquivo inteiro, ordenado e sem duplicados.

**Ferramentas:** `sort`, `uniq`, `sed`

<details>
<summary>Como resolvi</summary>

1. Um arquivo enorme de palavras repetidas. `sort arquivo | uniq | sed -n '33p'`.
2. O `uniq` só compara linhas vizinhas, e por isso o `sort` vem antes.
3. Sem ele, os duplicados ficam espalhados e a linha 33 muda.

</details>

**Resultado:** Uma palavra. *[flag omitida]*

## 4. Palavra na linha 100, mas em Base64

`ofuscação` `texto` · arquivo: `of`

**O que foi pedido:** Decodificar um arquivo e achar a palavra única na linha 100.

**Escopo da busca:** Cada linha, decodificada uma a uma.

**Ferramentas:** `file`, `base64`, `sort`, `uniq`, `sed`

<details>
<summary>Como resolvi</summary>

1. `base64 -d` direto no arquivo falhou com erro de padding, porque cada linha é um Base64 independente.
2. Resolvi com um laço: `while read -r linha; do echo "$linha" | base64 -d; done < arquivo | sort | uniq | sed -n '100p'`.
3. Aqui o `echo` do laço decodifica uma linha por vez.

</details>

**Resultado:** Uma palavra. *[flag omitida]*

## 5. Log de IDS

`rede` `pcap` · arquivo: `ids.log`

**O que foi pedido:** Achar o ID do 10º pacote e o valor do ACK numa captura de IDS.

**Escopo da busca:** Os pacotes que sobram depois de remover o ruído da captura.

**Ferramentas:** `tshark`, `Wireshark`

<details>
<summary>Como resolvi</summary>

1. Filtrei com `tshark` tudo que era ruído:
2. HTTP comum, retransmissões, ACK duplicado e pacotes fora de ordem (`tcp.analysis.*`).
3. Depois peguei o 10º pacote do que sobrou.
4. Os campos (IP Identification e ACK bruto) li no Wireshark e converti o ACK de decimal para hexadecimal.
5. Cuidado: o 10º pacote da lista filtrada não é o pacote número 10 da captura.
6. Contar sem filtrar dá outro resultado.

</details>

**Resultado:** Um número e um valor hexadecimal. *[flag omitida]*

## 6. Criação de usuário suspeita (Windows)

`forense` `windows` · arquivo: `windows.evtx`

**O que foi pedido:** Descobrir qual usuário foi criado e em qual grupo entrou, num log de eventos do Windows.

**Escopo da busca:** Os eventos do Sysmon no log, em ordem cronológica.

**Ferramentas:** `PowerShell`, `Get-WinEvent`

<details>
<summary>Como resolvi</summary>

1. Abri o `.evtx` no Bloco de Notas só para olhar.
2. Dá para ver comandos do Sysmon espalhados entre caracteres ilegíveis (as letras aparecem separadas por espaços, em UTF-16, então a busca com Ctrl+F não acha).
3. Depois escrevi um script em PowerShell: `Get-WinEvent -Path ... -Oldest` para ter ordem cronológica, filtro pelo provedor Sysmon, conversão de cada evento para XML com `[xml]$_.ToXml()` e leitura do campo `CommandLine`, filtrando por `net`.
4. O Bloco de Notas serviu para descobrir onde olhar, e o PowerShell para provar.

</details>

**Resultado:** Um nome de usuário e um grupo. *[flag omitida]*

## 7. Filtro em `passwd`

`linux` `regex` · arquivo: `passwd.txt`

**O que foi pedido:** Contar usuários cujo nome começa com vogal, tem a terceira letra consoante e usam o shell bash.

**Escopo da busca:** As linhas do arquivo de contas, campo a campo.

**Ferramentas:** `grep`, `wc`

<details>
<summary>Como resolvi</summary>

1. Contar usuários cuja primeira letra é vogal, a terceira é consoante e o shell é `/bin/bash`.
2. Pensei no arquivo como campos separados por `:`.
3. O nome de usuário é o primeiro campo, e o shell é o último.
4. Montei uma regex ancorada com `grep -E` e contei com `wc -l`.
5. Ancorar o começo (`^`) e o fim (`$`) é o que impede pegar linhas que só contêm o texto no meio.

</details>

**Resultado:** Um número. *[flag omitida]*

## 8. Auditoria de regras de firewall

`firewall` `texto` · arquivo: `rules.txt`

**O que foi pedido:** Listar as portas TCP abertas para qualquer origem, da menor para a maior.

**Escopo da busca:** As regras de aceitação e a linha seguinte de cada uma.

**Ferramentas:** `head`, `grep`, `cut`, `sort`, `paste`

<details>
<summary>Como resolvi</summary>

1. O dump tinha o `ACCEPT tcp` numa linha e a porta (`dpt:`) na seguinte, o que quebra qualquer filtro de uma linha só.
2. Usei `grep -A 1` para trazer a linha seguinte, limpei o que não era porta, ordenei com `sort -n` e juntei com `paste -sd,`.
3. A ordem numérica importa: `sort` sem `-n` põe 11122 antes de 4636.

</details>

**Resultado:** Uma lista de portas. *[flag omitida]*

## 9. Processo suspeito no Windows

`forense` `windows` · arquivo: `analise.zip` (lista de tarefas e `netstat`)

**O que foi pedido:** Achar o processo malicioso, o IP e a porta com que ele se comunica.

**Escopo da busca:** As conexões em estado de tentativa de conexão e o PID de cada uma.

**Ferramentas:** `netstat`, `tasklist`

<details>
<summary>Como resolvi</summary>

1. Dois arquivos, a lista de tarefas e o `netstat`.
2. Procurei no `netstat` conexões travadas em `SYN_SENT`: o processo local mandou o SYN e o destino nunca respondeu, padrão típico de shell reverso tentando falar com um servidor de comando e controle.
3. Depois cruzei o PID com a lista de tarefas para chegar ao nome do processo.

</details>

**Resultado:** Um nome de processo e um endereço com porta. *[flag omitida]*

## 10. Tentativas de login na madrugada

`logs` `linux` · arquivo: `auth.log`

**O que foi pedido:** Achar o primeiro IP com falha de autenticação numa janela de uma hora.

**Escopo da busca:** O log de autenticação, só da hora indicada.

**Ferramentas:** `grep`, `head`

<details>
<summary>Como resolvi</summary>

1. `grep "Apr 22 03:" auth.log | grep -E "Failed|Failure" | head -n 1`.
2. A primeira parte restringe a hora, a segunda restringe a falhas e o `head` pega a primeira, porque o log já vem em ordem cronológica.

</details>

**Resultado:** Um endereço IP. *[flag omitida]*

## 11. Primeiro host de uma sub-rede

`redes` `sub-redes` · arquivo: `net.txt`

**O que foi pedido:** Calcular o primeiro host válido de uma sub-rede.

**Escopo da busca:** O IP e a máscara do arquivo.

**Ferramentas:** `cat`

<details>
<summary>Como resolvi</summary>

1. Do arquivo tirei o IP e a máscara.
2. Tamanho do bloco = 256 menos o octeto da máscara.
3. Achei em qual bloco o IP cai, o endereço de rede é o início do bloco e o primeiro host é o endereço de rede mais um.
4. Fiz à mão, sem calculadora, para entender o mecanismo.

</details>

**Resultado:** Um endereço IP. *[flag omitida]*

## 12. VLSM em 4 setores

`redes` `sub-redes` · arquivo: `subnet_plan.txt`

**O que foi pedido:** Achar o broadcast da sub-rede do RH num plano VLSM.

**Escopo da busca:** Os blocos de cada setor, do maior para o menor.

**Ferramentas:** `ipcalc`

<details>
<summary>Como resolvi</summary>

1. Ordenei os setores do maior para o menor, que é o que evita sobreposição.
2. Para cada um escolhi o menor bloco que cabe (hosts mais 2 reservados) e usei o `ipcalc` bloco a bloco, porque ele valida um bloco por vez.
3. O broadcast de cada bloco mostra onde o próximo começa.

</details>

**Resultado:** Um endereço IP. *[flag omitida]*

## 13. Ferramenta instalada no servidor

`logs` `linux` · arquivo: `linux.zip` (`/var/log`)

**O que foi pedido:** Descobrir qual ferramenta de análise de vulnerabilidades foi instalada no servidor.

**Escopo da busca:** As instalações registradas no log do gerenciador de pacotes.

**Ferramentas:** `grep`, `dpkg.log`

<details>
<summary>Como resolvi</summary>

1. No `dpkg.log` procurei `status installed` e excluí o ruído com `grep -vE "lib|fonts|desktop|theme"`.
2. Funcionou, mas esse filtro é arriscado: pode esconder pacote legítimo que contenha "lib" no nome.
3. Num caso real eu cruzaria o resultado com o `auth.log` (quem usou `sudo` e quando) antes de concluir.

</details>

**Resultado:** O nome de uma ferramenta. *[flag omitida]*

## 14. "ELF" que era texto

`ofuscação` · arquivo: `file`, um texto ASCII

**O que foi pedido:** Descobrir a mensagem que um script suspeito mostra quando é executado.

**Escopo da busca:** O conteúdo do arquivo, sem executar o script.

**Ferramentas:** `file`, `xxd`, `base64`

<details>
<summary>Como resolvi</summary>

1. O nome sugeria binário, o `file` disse ASCII text.
2. Hexadecimal de novo: `xxd -r -p` revelou um script com Base64.
3. Decodifiquei o Base64 sem executar o script.
4. A resposta veio com um caractere trocado, e a flag oficial era a versão corrigida.
5. Nesse caso vale conferir o formato, porque a flag não pedia o texto bruto.

</details>

**Resultado:** Uma frase curta. *[flag omitida]*

## 15. Palavra que aparece 50 vezes

`texto` `ofuscação` · arquivo: `desafio_filtro.txt`

**O que foi pedido:** Achar a palavra que aparece exatamente 50 vezes antes de ser codificada.

**Escopo da busca:** A lista inteira, decodificada e contada.

**Ferramentas:** `base64`, `sort`, `uniq`, `grep`

<details>
<summary>Como resolvi</summary>

1. O mesmo laço de Base64 do desafio 4, seguido de `sort | uniq -c | sort -n | grep -E "^\s*50\s"`.
2. O `uniq -c` conta e o segundo `sort -n` ordena pela contagem.
3. O `grep` precisa da âncora e do espaço depois do número, para não pegar 150 ou 500.

</details>

**Resultado:** Uma palavra. *[flag omitida]*

## Padrões que se repetem

| Padrão | Onde apareceu |
|---|---|
| `sort` antes de `uniq` | 3, 4, 15 |
| Decodificar em camadas (hex, Base64) | 2, 14 |
| Laço `while read` quando o Base64 é por linha | 4, 15 |
| Âncoras (`^`, `$`) e `-w` em regex | 7, 15 |
| Reduzir o ruído antes de contar linhas | 5, 8, 13 |
| Ler sem executar | 2, 14 |

## O que levo disso

- Começar por `file` e pela assinatura do conteúdo evita as tentativas erradas.
- Um pipeline curto é auditável: cada etapa tem uma razão que dá para explicar.
- Filtros por exclusão (o `grep -v` do desafio 13) são rápidos, mas podem esconder o que importa. Vale validar por outro caminho.
- Automatizar uma vez (o laço Base64) compensa na segunda vez que o problema aparece.
