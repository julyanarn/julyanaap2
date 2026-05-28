# Landing pessoal — J. R. Neiva

Arquivos criados:

- `index.html` — página principal
- `styles.css` — estilos
- `script.js` — script mínimo para atualizações dinâmicas
- `assets/` — placeholders SVG para avatar e fotos

O que eu já fiz:

- Estruturei um layout limpo e responsivo em português.
- Adicionei botões que apontam para `https://www.instagram.com/j.r.neiva/`.

Próximos passos (opções):

1. Substituir placeholders por miniaturas reais do Instagram
   - Posso baixar as N últimas imagens públicas e colocá-las em `assets/`.
   - Preciso que confirme o número de imagens desejadas (ex: 6).

2. Preencher automaticamente nome, função e bio
   - Posso extrair a bio pública do perfil e inserir em `index.html`.

3. Publicar
   - Local: usar `python -m http.server 8000` na pasta `personal-landing` (PowerShell):

```powershell
cd personal-landing
python -m http.server 8000
```

- Ou use a extensão Live Server do VS Code.

Se desejar que eu baixe e substitua as imagens do Instagram agora, responda com o número de imagens (ex: "6"), e eu vou tentar buscar e salvar em `assets/` e atualizar a galeria automaticamente.