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
- Alvo: 4 faixas de salário mensal: até R$ 5 mil · R$ 5–10 mil · R$ 10–20 mil · acima de R$ 20 mil
- Por que faixa e não valor exato? Salário autodeclarado é ruidoso, e faixa é mais honesto e fácil de entender.

### Slide 4 · Fonte de dados (Canvas)
- *Stack Overflow Developer Survey* 2024 + 2025, dados abertos
- 114 mil respostas no mundo → 2.200 do Brasil → **1.169 profissionais** após a limpeza
- Variáveis: experiência, escolaridade, área, modelo de trabalho e **45 habilidades** (linguagens, bancos, nuvem, frameworks)
- Gráfico: *Quantos profissionais em cada faixa salarial*

### Slide 5 · Preparação dos dados
- USD anual → R$ mensal (cotação R$ 5,40)
- Filtro: só quem trabalha; salários entre R$ 1.500 e R$ 60.000
- Categorias traduzidas e agrupadas; habilidades viram colunas 0/1
- Tudo num **Pipeline** do scikit-learn (imputação, padronização, one-hot)

### Slide 6 · O que os dados mostram (EDA)
- Gráfico: *Salário mediano por anos de experiência* (de R$ 3,8 mil com 0–2 anos a R$ 18 mil com 20+)
- Gráfico: *Diferença no salário mediano por skill* (DynamoDB, Go, Bash e Redis no topo; PHP e MySQL embaixo)
- Lembrar: **correlação não é causa**

### Slide 7 · Solução proposta: comparação de modelos (Canvas)
- 7 algoritmos com validação cruzada 5-fold: Baseline, Regressão Logística, KNN, SVM, Árvore, Random Forest, MLP
- Gráfico: *F1-macro na validação cruzada*
- **Vencedor: Random Forest** (F1 ≈ 0,47), seguido de perto pelo SVM

### Slide 8 · Resultado no teste
- Acerta a **faixa exata em 43%** (chutar a faixa mais comum acerta 32%)
- Acerta a faixa **ou erra por uma só em 88%**
- Gráfico: *Matriz de confusão*: os erros ficam quase sempre na faixa vizinha
- Gráfico: *Variáveis mais importantes*: experiência > modelo de trabalho > escolaridade > skills de nuvem

### Slide 9 · O app (demo ao vivo)
- Streamlit + modelo salvo com joblib, publicado no Streamlit Community Cloud
- Mostrar: preencher um perfil → faixa + probabilidades + **"o que estudar a seguir"**
- Pergunte para a turma: "Quem caiu em qual faixa?"

### Slide 10 · Indicadores qualitativos e limitações (Canvas)
- ✅ Ajuda o estudante a decidir o que estudar
- ✅ Engajamento: a turma testou ao vivo
- ✅ Transparente: mostra probabilidades e limitações
- ⚠️ Amostra enviesada (devs experientes, muitos remotos para fora): valores acima da média nacional
- ⚠️ Só área de tecnologia; salário autodeclarado
- **Próximos passos:** dados de vagas brasileiras (ex.: LinkedIn, Glassdoor), inglês como variável, mais anos de pesquisa
