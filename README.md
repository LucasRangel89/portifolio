# Portfólio do Lucas Rangel

Página única e simples, feita só com HTML e CSS (sem JavaScript, sem
framework e sem ferramentas pagas). Os textos e a estrutura ficam em
`index.html`, o visual fica em `styles.css`, e as fontes locais ficam em
`assets/fontes/`.

## Como ver a página no seu computador

1. Abra a pasta deste projeto.
2. Dê dois cliques no arquivo `index.html`, ou arraste-o para a janela do
   navegador.

É só isso: a página abre no navegador, como qualquer site.

## Como mudar o estado de um projeto

Cada projeto tem uma etiqueta de estado (por exemplo: `em uso`,
`funcionando`, `vitrine`, `para emprestar`, `na fila` ou `nas brechas`).

1. Abra `index.html` em um editor de texto.
2. Procure o nome do projeto (por exemplo: `Biblioteca`).
3. Logo acima do título `<h3>`, encontre a linha:
   ```html
   <span class="estado">em uso</span>
   ```
4. Troque apenas o texto entre `>` e `</span>`.

## Como mudar a marca de quatro casas (P O E C)

Cada projeto mostra quatro quadrados na ordem **P** (Preservar),
**O** (Organizar), **E** (Estudar) e **C** (Criar):

- **P e O** preenchidos usam a classe `casa casa--guardar` (azul).
- **E e C** preenchidos usam a classe `casa casa--usar` (vermelho).
- Casa **vazia** usa apenas `casa`.

Exemplo (Biblioteca: P, O e E preenchidos; C vazio):

```html
<span class="marca" role="img" aria-label="Gestos: preservar, organizar e estudar">
  <span class="casa casa--guardar" aria-hidden="true">P</span>
  <span class="casa casa--guardar" aria-hidden="true">O</span>
  <span class="casa casa--usar" aria-hidden="true">E</span>
  <span class="casa" aria-hidden="true">C</span>
</span>
```

Ao mudar uma casa, lembre de atualizar também:
1. O texto `aria-label="..."` (para leitores de tela).
2. A linha correspondente do projeto na tabela **Mapa do acervo** (logo no
   início de `index.html`).

## Publicação

A página está publicada com o GitHub Pages (hospedagem gratuita do
próprio GitHub) a partir deste repositório, `portifolio`:

https://lucasrangel89.github.io/portifolio/

A branch `main` publica automaticamente. Para testar mudanças com
segurança, trabalhe em uma branch separada e abra um Pull Request antes
de juntar na `main`.

## Estrutura dos arquivos

- `index.html` — todo o conteúdo, o mapa do acervo e os cartões.
- `styles.css` — cores (`:root`), fontes, espaçamentos e layout de
  celular e computador.
- `assets/fontes/` — arquivos WOFF2 das fontes Archivo e Literata e suas
  licenças OFL.
- `assets/favicon.svg` — ícone da aba do navegador (grade 2×2).
- `assets/og-image.png` — imagem de compartilhamento (1200×630).
- `assets/projetos/` — capturas estáticas dos projetos.
- `assets/animacoes/` — GIFs de demonstração (só carregam quando a
  pessoa abre "Ver funcionando").
- `.nojekyll` — arquivo vazio que diz ao GitHub Pages para servir os
  arquivos como estão.
