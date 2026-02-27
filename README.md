## Wordlist de E-mails a partir de Nomes

Este repositório contém o script `wordlist-users.py`, um gerador de **wordlist de e-mails** a partir de uma lista de nomes.

### Como o script funciona

- **Entrada**: um arquivo `.txt` com um nome por linha (pode conter nome completo, sobrenomes, etc.).
- **Limpeza dos nomes**:
  - Remove acentos (`José` → `Jose`).
  - Remove caracteres especiais, mantendo apenas letras e números.
  - Converte tudo para minúsculas.
- **Combinações geradas**:
  - Junta as palavras do nome em diferentes formas:
    - `nome`, `sobrenome`, `nomesobrenome`, `sobrenomenome`, etc. (todas as permutações possíveis).
    - Com ponto: `nome.sobrenome`, `sobrenome.nome`, etc.
    - Com underline: `nome_sobrenome`, `sobrenome_nome`, etc.
    - Inicial do primeiro nome + resto: `nomenome`, `n.sobrenome`, etc., dependendo da quantidade de palavras.
- **Domínio**: é sempre anexado ao final (ex.: `@empresa.com.br`).
- **Saída**: um arquivo `.txt` com **e-mails únicos**, um por linha.

### Requisitos

- Python 3.x
- Biblioteca `tqdm` instalada:

### Formato do arquivo de entrada

Crie um arquivo de texto simples (por exemplo, `nomes.txt`) onde cada linha contém um nome ou combinação de nome/sobrenome:

```text
João da Silva
Maria Clara Souza
Carlos Eduardo
Ana Júlia
```

O script irá limpar e combinar esses nomes para gerar possíveis e-mails.

### Uso básico

No terminal, dentro da pasta do projeto, execute:

```bash
python wordlist-users.py -i nomes.txt -o emails.txt -d empresa.com.br
```

- **`-i` / `--input`**: caminho para o arquivo de entrada com os nomes.
- **`-o` / `--output`**: caminho/nome do arquivo de saída onde os e-mails serão salvos.
- **`-d` / `--domain`**: domínio alvo (sem ou com `@`; o script adiciona o `@` se faltar).

Exemplo:

```bash
python wordlist-users.py \
  -i nomes.txt \
  -o emails-empresa.txt \
  -d empresa.com.br
```

Após a execução, o arquivo `emails-empresa.txt` conterá algo como:

```text
ana.julia@empresa.com.br
anajulia@empresa.com.br
ajulia@empresa.com.br
carlos.eduardo@empresa.com.br
carloseduardo@empresa.com.br
...
```

### Notas e boas práticas

- **Tamanho da lista**: dependendo da quantidade de nomes e de palavras por linha, o número de combinações pode crescer bastante. Tenha isso em mente ao escolher o arquivo de entrada.
- **Idiomas/caracteres especiais**: acentos e caracteres especiais são removidos automaticamente.
- **Domínio**: sempre informe somente o domínio (ex.: `empresa.com`, `empresa.com.br`). Não inclua usuário antes de `@`.

### Ajuda pelo terminal

Você pode ver o help completo executando:

```bash
python wordlist-users.py -h
```

Isso exibirá um resumo dos parâmetros disponíveis e uma descrição do script.