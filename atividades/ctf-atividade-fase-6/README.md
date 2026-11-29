---
tipo: atividade de curso
periodo: 2026
formato: 10 desafios principais e 10 questões de comandos
---

# CTF de atividade: 20 desafios

![tipo](https://img.shields.io/badge/tipo-atividade-blue)
![desafios](https://img.shields.io/badge/desafios-10_%2B_10-green)

Atividade de CTF com 10 desafios principais e 10 de um teste prático. Cada desafio tem o arquivo, o que foi pedido, o escopo da busca, as ferramentas e o passo a passo. Os arquivos não estão no repo, então os comandos servem para entender o método, não para repetir o desafio.

> **Aviso:** o que foi omitido de propósito aparece em *itálico entre colchetes*, como *[flag omitida]*.

## Ferramentas

`grep`, `awk`, `sort`, `uniq`, `strings`, Python (`scapy`, `Pillow`, `numpy`), Wireshark, `exiftool`, `steghide`, Tor Browser.

## Resumo dos desafios principais

| # | Desafio | Categoria | Ferramentas |
|---|---|---|---|
| 1 | [Informações Sensíveis](#1-informações-sensíveis) | `logs` `cripto clássica` | `awk`, `sort`, `uniq`, `Python` |
| 2 | [Log de Sistema](#2-log-de-sistema) | `logs` `windows` | `strings`, `diff`, `Python` |
| 3 | [Log de Sistema, o Retorno](#3-log-de-sistema-o-retorno) | `logs` `windows` | `strings`, `diff`, `Python` |
| 4 | [O Poder do Shell](#4-o-poder-do-shell) | `linux` `regex` | `grep` |
| 5 | [Ataque no Dia de Natal](#5-ataque-no-dia-de-natal) | `logs` `linux` | `grep`, `awk`, `sort`, `uniq` |
| 6 | [Passando Cola no CTF](#6-passando-cola-no-ctf) | `pcap` `rede` | `Wireshark`, `Python`, `Scapy` |
| 7 | [Monumento?](#7-monumento) | `osint` | `exiftool` |
| 8 | [Trade Offer](#8-trade-offer) | `esteganografia` | `Python`, `NumPy`, `Pillow` |
| 9 | [Submundo](#9-submundo) | `pcap` `osint` | `strings`, `grep`, `Tor Browser` |
| 10 | [Evidência](#10-evidência) | `esteganografia` `osint` | `steghide`, `exiftool` |

## 1. Informações Sensíveis

`logs` `cripto clássica` · arquivo: `ctf.log`

**O que foi pedido:** Descobrir qual informação um atacante tentava obter, a partir de um log de acesso HTTP.

**Escopo da busca:** As requisições únicas e os User-Agents do log, depois do ruído removido.

**Ferramentas:** `awk`, `sort`, `uniq`, `Python`

<details>
<summary>Como resolvi</summary>

1. Contei as requisições com `awk -F'"' '{print $2}' ctf.log | sort | uniq -c | sort -rn`. Sobraram três pedidos que não eram páginas reais e continham `%7B` e `%7D` (chaves codificadas na URL).
2. Em ordem cronológica, os três pedaços formavam um texto cifrado.
3. Como o texto claro começa com o prefixo conhecido da flag, calculei a chave letra a letra: `chave[i] = (cifra[i] - claro[i]) mod 26`. Só aparecia o começo da chave.
4. A chave completa estava num User-Agent fora do padrão, achado com `awk -F'"' '{print $6}' ctf.log | sort | uniq -c | sort -rn`.
5. Decifrei com uma função curta em Python, repetindo a chave sobre o texto e sem consumir a chave nos símbolos `_`, `{` e `}`.

</details>

**Resultado:** Uma expressão com palavras em português e inglês. *[flag omitida]*

## 2. Log de Sistema

`logs` `windows` · arquivo: `grep_flag.evtx`

**O que foi pedido:** Obter a flag a partir de um log de eventos do Windows.

**Escopo da busca:** As strings em UTF-16 do log, comparadas com as de um segundo log quase idêntico.

**Ferramentas:** `strings`, `diff`, `Python`

<details>
<summary>Como resolvi</summary>

1. Os dois logs eram quase iguais, então comparar era o atalho: `diff <(strings -el a.evtx | sort -u) <(strings -el b.evtx | sort -u)`. A opção `-el` lê strings em UTF-16 de 16 bits.
2. Em cada log sobraram duas linhas: um `certutil -decode` com um payload em Base64 e um comando com uma palavra, que era a chave.
3. Decodifiquei em duas camadas: Base64, depois hexadecimal, depois XOR com a chave.

</details>

**Resultado:** Uma palavra. *[flag omitida]*

## 3. Log de Sistema, o Retorno

`logs` `windows` · arquivo: `grep_grep.evtx`

**O que foi pedido:** Mesmo tipo de desafio, com outro log.

**Escopo da busca:** As mesmas linhas de diferença entre os dois logs.

**Ferramentas:** `strings`, `diff`, `Python`

<details>
<summary>Como resolvi</summary>

1. Repeti o método do desafio anterior com o segundo arquivo: diferença entre os logs, payload em Base64 e a palavra do comando como chave.
2. A decodificação foi a mesma: Base64, hexadecimal e XOR.

</details>

**Resultado:** Uma expressão com duas palavras. *[flag omitida]*

## 4. O Poder do Shell

`linux` `regex` · arquivo: `users.txt`

**O que foi pedido:** Achar, entre 1098 usuários, o nome com `e` como segunda letra e `u` como quarta.

**Escopo da busca:** Só o começo de cada linha.

**Ferramentas:** `grep`

<details>
<summary>Como resolvi</summary>

1. Montei a regex ancorada no início: `^`, qualquer letra, `e`, qualquer letra, `u`.
2. Contei primeiro com `grep -icE '^.e.u' users.txt` para ter certeza de que só havia um resultado, e depois listei com `grep -iE`.

</details>

**Resultado:** Um nome próprio. *[flag omitida]*

## 5. Ataque no Dia de Natal

`logs` `linux` · arquivo: `access_log`

**O que foi pedido:** Dizer o nome do malware que fez requisições no dia 25 de dezembro.

**Escopo da busca:** O campo User-Agent das requisições daquele dia.

**Ferramentas:** `grep`, `awk`, `sort`, `uniq`

<details>
<summary>Como resolvi</summary>

1. Filtrei o dia com `grep '25/Dec' access_log`.
2. Extraí o User-Agent com `awk -F'"' '{print $6}'` e contei com `sort | uniq -c | sort -rn`.
3. O mais frequente era um scanner conhecido, fazendo requisições `HEAD` a painéis administrativos.

</details>

**Resultado:** O nome de um scanner. *[flag omitida]*

## 6. Passando Cola no CTF

`pcap` `rede` · arquivo: `flag.pcap`

**O que foi pedido:** Achar a flag que dois alunos trocaram numa conversa capturada.

**Escopo da busca:** O tráfego de uma porta fora do padrão.

**Ferramentas:** `Wireshark`, `Python`, `Scapy`

<details>
<summary>Como resolvi</summary>

1. No Wireshark, abri a conversa com *Follow, TCP Stream*. Era texto puro numa porta incomum.
2. Repeti no Python com Scapy, imprimindo o payload dos pacotes dessa porta, para confirmar o que vi na interface.

</details>

**Resultado:** Um código curto, dito pelos dois na conversa. *[flag omitida]*

## 7. Monumento?

`osint` · arquivo: `london.jpg`

**O que foi pedido:** A partir de uma foto, chegar ao segundo nome de um filósofo ligado à cidade que dá nome ao monumento.

**Escopo da busca:** Os metadados da imagem, depois pesquisa aberta.

**Ferramentas:** `exiftool`

<details>
<summary>Como resolvi</summary>

1. Li os metadados com `exiftool london.jpg | grep -i comment`. O comentário trazia o nome do arquivo original, que identificava a estátua.
2. O nome oficial da estátua é o de um memorial a um conde, que por sua vez leva o nome de uma cidade.
3. O filósofo ligado a essa cidade e ao título de nobreza tem o segundo nome que a flag pedia.

</details>

**Resultado:** Um nome próprio. *[flag omitida]*

## 8. Trade Offer

`esteganografia` · arquivo: `trade.png`

**O que foi pedido:** Analisar uma imagem com uma proposta de troca e decidir se aceita.

**Escopo da busca:** O bit menos significativo do canal vermelho de todos os pixels.

**Ferramentas:** `Python`, `NumPy`, `Pillow`

<details>
<summary>Como resolvi</summary>

1. Extraí o bit menos significativo do canal R de cada pixel e juntei em bytes.
2. A armadilha: o conteúdo não tinha o prefixo da flag nem a palavra flag. Procurei qualquer ASCII imprimível.
3. O alfabeto `A-Z` e `2-7` indica Base32, não Base64. Decodifiquei e vi pontos e traços: código Morse.
4. A cadeia foi LSB, Base32 e Morse.

</details>

**Resultado:** Uma frase curta, em maiúsculas. *[flag omitida]*

## 9. Submundo

`pcap` `osint` · arquivo: `submundo.pcap`

**O que foi pedido:** Descobrir qual site .onion um colaborador acessou e somar os gastos de 2018 a 2023.

**Escopo da busca:** O tráfego em texto claro da captura e, para o nome do site, a própria rede Tor.

**Ferramentas:** `strings`, `grep`, `Tor Browser`

<details>
<summary>Como resolvi</summary>

1. Os valores dos gastos estavam em texto claro: `strings -n 4 submundo.pcap | grep -nE 'gastos|20[0-9]{2} *-'`. Somei os seis anos.
2. O endereço .onion estava na captura *[endereço omitido]*, mas o nome do site não. Um serviço v3 só abre na rede Tor, então abri no Tor Browser e li o título da página.
3. O serviço era intermitente e dava timeout nas primeiras tentativas. Timeout comum é serviço ocupado, diferente de onion não encontrado. Insisti e pedi um circuito novo (`Ctrl+Shift+L`).

</details>

**Resultado:** O nome de uma empresa e a soma, separados por sublinhado. *[flag omitida]*

## 10. Evidência

`esteganografia` `osint` · arquivo: `evidencia.jpeg`, `fire.jpg`

**O que foi pedido:** Entender um bilhete recolhido na casa de um desenvolvedor de ransomware.

**Escopo da busca:** O bilhete, o e-mail que ele continha e a resposta automática que voltava.

**Ferramentas:** `steghide`, `exiftool`

<details>
<summary>Como resolvi</summary>

1. O bilhete trazia um endereço de e-mail *[omitido]*.
2. Enviei uma mensagem e recebi uma resposta automática com uma imagem e um texto dizendo que a senha estava ali.
3. Li o texto ao pé da letra: a senha era a palavra que ele indicava. Extraí com `steghide extract -sf fire.jpg -p "palavra"`.
4. Perdi tempo testando o nome do meme como senha, no arquivo errado. Conferi os hashes dos dois arquivos contra o download oficial para descartar corrupção.

</details>

**Resultado:** Uma frase longa, em português. *[flag omitida]*


## Teste prático: 10 questões de comandos

Perguntas curtas de completar ou interpretar comandos. Os detalhes de cada resposta ficam fora, porque a resposta é o próprio comando. O que cada uma testava:

| # | Tema | Conceito cobrado |
|---|---|---|
| 1 | `tcpdump` | Captura em uma interface com filtro de porta |
| 2 | `nmap` | Varredura sem flags TCP num serviço de compartilhamento de arquivos |
| 3 | Handshake TCP | Ler as flags do segundo pacote da conexão |
| 4 | `tcpdump` + `grep` | Ler uma captura e filtrar pela flag de Push |
| 5 | Porta de origem | Ler o formato `origem.porta > destino.porta` |
| 6 | FTP | Distinguir códigos do servidor de comandos do cliente |
| 7 | `steghide` | Parâmetros do comando de embutir um arquivo |
| 8 | Cifra de César | Decifrar com uma chave dada |
| 9 | Criptografia | Reconhecer simétrica ou assimétrica pelo esquema de chaves |
| 10 | `gpg` | Parâmetros do comando de cifrar para um destinatário |

Um ponto de atenção: nas questões de completar comando, a máscara pedia mais campos do que parecia, e uma delas não aceitava o token único.


## O que levo disso

- Em log, o sinal está no que destoa do volume: User-Agents e requisições únicas.
- Em esteganografia, procurar qualquer ASCII imprimível e reconhecer o alfabeto (Base32 e Base64 se confundem). As camadas se encadeiam.
- Ler o enunciado ao pé da letra: uma instrução que parecia ruído era literalmente a senha.
- Conferir o hash do arquivo antes de concluir que ele está corrompido.
