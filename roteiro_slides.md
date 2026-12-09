# Roteiro da apresentação: "Quanto valem suas skills?"

Cerca de 10 slides e 10 minutos. Os gráficos indicados estão no notebook: é só clicar com o botão direito → salvar imagem.

---

### Slide 1 · Abertura com QR code
- Título: **Quanto valem suas skills?**
- QR code grande no centro: "Aponte a câmera e descubra sua faixa salarial"
- Deixe a turma usando o app enquanto vocês apresentam.

### Slide 2 · O problema
- Estudante de TI não sabe quanto o mercado paga pelo que ele sabe, nem o que estudar para ganhar mais.
- **Pergunta:** dado o que eu sei hoje, em qual faixa salarial eu estaria?

### Slide 3 · Caracterização (Canvas)
- **Classificação multiclasse** (aprendizado supervisionado)
- Alvo: 3 faixas de salário mensal, com quase o mesmo número de pessoas: até R$ 10 mil · R$ 10–20 mil · acima de R$ 20 mil
- Por que faixa e não valor exato? Salário autodeclarado é ruidoso, e faixa é mais honesto e fácil de entender.

### Slide 4 · Fonte de dados (Canvas)
- *Stack Overflow Developer Survey* 2024 + 2025, dados abertos
- 204 mil respostas no mundo (edições 2023, 2024 e 2025) → 4.242 do Brasil → **2.428 profissionais** após a limpeza
- Variáveis: experiência, escolaridade, área, modelo de trabalho e **44 habilidades** (linguagens, bancos, nuvem, frameworks)
- Gráfico: *Quantos profissionais em cada faixa salarial*

### Slide 5 · Preparação dos dados
- Quem respondeu em reais: valor anual ÷ 12. Outras moedas: dólar × R$ 5,40 ÷ 12
- **Achado na limpeza:** 206 brasileiros digitaram o salário **mensal** no campo anual (ex.: "R$ 12 mil por ano"). Corrigimos tratando valores abaixo de R$ 30 mil como mensais
- Experiência em branco (24% em 2024) preenchida com "anos programando profissionalmente"
- Filtro: só quem trabalha; salários entre R$ 1.500 e R$ 60.000
- Categorias traduzidas e agrupadas; habilidades viram colunas 0/1
- Tudo num **Pipeline** do scikit-learn (imputação, padronização, one-hot)

### Slide 6 · O que os dados mostram (EDA)
- Gráfico: *Salário mediano por anos de experiência* (de R$ 5,5 mil com 0–2 anos a R$ 17,5 mil com 20+)
- Gráfico: *Diferença no salário mediano por skill* (Go, DynamoDB, Redis e Bash no topo; PHP, Vercel e MySQL embaixo)
- Lembrar: **correlação não é causa**

### Slide 7 · Solução proposta: comparação de modelos (Canvas)
- 6 algoritmos com validação cruzada 5-fold (Regressão Logística, KNN, SVM, Árvore, Random Forest, MLP) contra um **baseline** que sempre chuta a faixa mais comum
- Gráfico: *F1-macro na validação cruzada*
- **Vencedor: Random Forest** (F1 ≈ 0,58), seguido pelo SVM (0,56) e pelo MLP (0,56). Baseline: 0,18

### Slide 8 · Resultado no teste
- Acerta a **faixa exata em 57%** (chutar a faixa mais comum acerta 38%)
- **F1-macro 0,57** contra 0,18 do baseline: o modelo realmente distingue as 3 faixas
- **Erros graves** (pular uma faixa inteira): 7% contra 27% do chute
- Gráfico: *Matriz de confusão*: mais de 4 em cada 5 erros caem na faixa vizinha
- Gráfico: *Variáveis mais importantes*: experiência > anos programando > trabalha para fora > modelo de trabalho > PHP > porte da empresa

### Slide 9 · Como melhoramos o modelo
- Versão inicial 44% → ajustar hiperparâmetros 44% → Gradient Boosting 40% → só mais dados (2023) 44% → novas variáveis 47% → mais dados + novas variáveis 50% → **3 faixas equilibradas 59%** (validação cruzada; o chute vai só de 35% para 38%)
- Novas variáveis: trabalha para fora, vínculo (CLT/PJ), porte da empresa, lidera equipe, idade, anos programando
- Lição: dado informativo pesa mais do que trocar de algoritmo; o teto vem do ruído do salário autodeclarado

### Slide 10 · O app (demo ao vivo)
- Streamlit + modelo salvo com joblib, publicado no Render
- Mostrar: preencher um perfil → faixa + probabilidades + **"o que estudar a seguir"**
- Pergunte para a turma: "Quem caiu em qual faixa?"

### Slide 11 · Indicadores qualitativos e limitações (Canvas)
- ✅ Ajuda o estudante a decidir o que estudar
- ✅ Engajamento: a turma testou ao vivo
- ✅ Transparente: mostra probabilidades e limitações
- ⚠️ Amostra enviesada (ganham acima da média nacional, principalmente no início de carreira): valores acima da média nacional
- ⚠️ Só área de tecnologia; salário autodeclarado
- **Próximos passos:** dados de vagas brasileiras (ex.: LinkedIn, Glassdoor), inglês como variável, mais anos de pesquisa
