# Daniel Chagas

[Currículo vivo](https://danielbchagas.github.io/) · [Versão em PDF](https://danielbchagas.github.io/Daniel-Chagas-CV.pdf)

Site estático em português, publicado pelo GitHub Pages a partir da raiz da branch `main`. A página usa HTML, CSS, JavaScript e ilustrações em SVG locais. O conteúdo e os links continuam disponíveis com o JavaScript desativado.

## Atualizar o currículo

1. Edite o [index.html](index.html). A seção [Experiência](https://danielbchagas.github.io/#experiencia) lista os nomes das empresas. Ao selecionar uma delas, o visitante vê o cargo e as entregas. Para acrescentar uma empresa, duplique um `details.job` dentro de `.career`, em ordem cronológica inversa, com um `id` único. Use o nome no `summary` e um resumo no primeiro parágrafo de `.job-info`. O segundo parágrafo do cargo atual também entra no PDF. Registre o período apenas em `PDF_PERIODS` no [gerador](tools/gerar_cv.py), usando o mesmo `id`. A [seção de competências](https://danielbchagas.github.io/#competencias) usa um bloco `.skill` por área. No parágrafo de cada bloco, envolva em `<span>` as competências que devem aparecer também no PDF.
2. Para atualizar o PDF, use Python 3.10 ou superior e execute os comandos abaixo na raiz do repositório.

   ```sh
   python -m pip install reportlab
   python tools/gerar_cv.py
   ```

3. Confira a diagramação de [Daniel-Chagas-CV.pdf](Daniel-Chagas-CV.pdf). O gerador usa o conteúdo da seção `main`, que precisa manter as tags fechadas e os caracteres especiais escapados. O PDF resume as entregas anteriores e inclui os detalhes do cargo atual. Se faltar espaço na página, o gerador avisa antes de salvar.
4. Para testar, execute `python -m http.server 8000 --bind 127.0.0.1` e abra [a prévia local](http://127.0.0.1:8000/).
5. Envie o HTML e o PDF atualizados para a branch `main`. Acompanhe a publicação em [Actions](https://github.com/danielbchagas/danielbchagas.github.io/actions).

## Arquivos

- [styles.css](styles.css) define a aparência, os tamanhos de tela e o formato para impressão.
- [site.js](site.js) controla a navegação, abre a empresa indicada pelo link e expande as seções ao imprimir.
- [assets](assets) contém a marca e a ilustração em camadas.
- [tools/gerar_cv.py](tools/gerar_cv.py) gera o PDF localmente. A hospedagem dispensa Python e Node.js.

O repositório é público. Confira o texto e os metadados dos arquivos antes de publicar.
