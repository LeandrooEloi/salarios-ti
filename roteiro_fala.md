# Roteiro de fala: "Quanto valem suas skills?"

**Tempo total:** cerca de 11 minutos, mais as perguntas. Leve cada slide no seu ritmo: o texto abaixo é uma sugestão para falar com suas palavras, não para ler.

**Antes de começar:** abra o app no celular uns 2 minutos antes (o Render gratuito "dorme" e leva até 1 minuto para acordar) e deixe a aba do app aberta no computador para a demonstração.

---

## Slide 1 · Capa (≈ 30 s)

> "Boa tarde! Nosso projeto se chama **Quanto valem suas skills?**. Antes de explicar qualquer coisa, já peço uma coisa: **apontem a câmera do celular para esse QR code**. Ele abre o nosso app. Vocês vão poder testar enquanto a gente apresenta, e no final a gente vê quem caiu em qual faixa."

*Dê uns segundos para a turma escanear antes de passar.*

---

## Slide 2 · O problema (≈ 45 s)

> "A ideia surgiu de uma dúvida bem comum aqui na EAJ: quem estuda tecnologia **não sabe quanto o mercado paga pelo que já sabe**. E também não sabe o que vale mais a pena estudar para ganhar mais.
>
> Então a pergunta do nosso projeto é: **com o que eu sei hoje, em qual faixa salarial eu estaria?**"

---

## Slide 3 · Canvas do projeto (≈ 45 s)

> "Seguindo o Canvas de Ciência de Dados, o projeto tem quatro blocos:
> 1. **O problema**, que é de **classificação**: prever a faixa salarial.
> 2. **A fonte de dados**: a pesquisa do Stack Overflow.
> 3. **A solução**: um pipeline com vários algoritmos e um app em Streamlit.
> 4. **Os indicadores**, para saber se o projeto funciona e se é útil.
>
> Vou passar por cada um rapidinho."

---

## Slide 4 · Caracterização do problema (≈ 1 min)

> "O nosso problema é de **classificação**, um tipo de aprendizado supervisionado. A gente tem o salário real de cada pessoa da pesquisa, e o modelo aprende a prever em qual dessas **3 faixas** ela está: até 10 mil, de 10 a 20, ou acima de 20 mil por mês. As três têm quase o mesmo número de pessoas.
>
> **A entrada** é o que o aluno informa: experiência, escolaridade, área, se trabalha remoto ou presencial, se trabalha para empresa de fora, se lidera equipe, o porte da empresa e quais das 44 habilidades ele tem: linguagens, bancos de dados, nuvem e frameworks.
>
> **Por que faixa e não o valor exato?** Porque o salário é informado pela própria pessoa e tem muito ruído. Prever uma faixa é mais honesto e mais fácil de entender."

---

## Slide 5 · Fontes de dados (≈ 45 s)

> "Os dados vêm da **Stack Overflow Developer Survey**, a maior pesquisa anual com profissionais de tecnologia do mundo. Os dados são abertos.
>
> Juntamos as edições de **2023, 2024 e 2025**: são mais de **200 mil respostas** no mundo. Filtrando o Brasil, sobram **4.242**. Depois da limpeza, ficamos com **2.428 profissionais**: só quem trabalha e informou um salário que faz sentido."

---

## Slide 6 · Preparação dos dados (≈ 1 min)

> "Antes de treinar, preparamos os dados em 5 passos: **filtrar** o Brasil, **converter** o salário anual para reais por mês, **limpar** valores irreais, **padronizar** as categorias em português e **codificar** cada habilidade como 0 ou 1, ou seja, se a pessoa tem ou não tem.
>
> E aqui teve um **achado** interessante: **206 brasileiros digitaram o salário mensal no campo que pedia o anual**. Alguém que ganha 12 mil por mês aparecia ganhando mil. Se a gente não corrigisse isso, o modelo ia aprender errado. Isso mostra por que é importante **olhar os dados antes de treinar**."

---

## Slide 7 · Análise exploratória (≈ 45 s)

> "Olhando os dados, o que mais chama atenção é a **experiência**. No início de carreira, o salário mediano fica em torno de **5,5 mil**. Entre 6 e 10 anos ele **quase triplica**, e chega a 17,5 mil para quem tem mais de 20 anos.
>
> Também ganha mais quem trabalha **para empresa de fora** (mediana de 35 mil), quem **lidera equipe** (17 mil) e quem trabalha **remoto** (15 mil, contra 12,5 mil no híbrido e 8 mil no presencial). Mas atenção: isso é **correlação, não causa**. Quem lidera equipe geralmente já tem mais experiência."

---

## Slide 8 · Comparação de modelos (≈ 1 min)

> "Para escolher o modelo, testamos **6 algoritmos vistos em aula**: KNN, SVM, regressão logística, árvore de decisão, Random Forest e uma rede neural MLP.
>
> Separamos **80% dos dados para treinar e 20% para o teste final**. E usamos **validação cruzada**: cada modelo é treinado e avaliado 5 vezes, em partes diferentes dos dados, para o resultado não depender da sorte.
>
> Também colocamos um **baseline**, que é um chute que sempre diz a faixa mais comum. Todo modelo tem que ganhar dele.
>
> O vencedor foi o **Random Forest**, com o SVM e a rede neural logo atrás. E todos ficaram bem acima do chute."

*Se perguntarem sobre a métrica:* "Usamos o **F1-macro**, que dá o mesmo peso para as 3 faixas. Assim o modelo não pode ignorar nenhuma delas."

---

## Slide 9 · Resultado no teste (≈ 1 min)

> "Esse é o resultado do Random Forest nos 20% de dados que ele **nunca viu**.
>
> Ele **acerta a faixa exata em 57%** dos casos, enquanto o chute acerta 38%. Parece pouco, mas o salário é informado pela própria pessoa, então tem bastante ruído. E o erro grave, que é pular uma faixa inteira, só acontece em **7%** das previsões. O chute erra assim 27% das vezes.
>
> O que mais pesa na previsão é a **experiência** (e há quantos anos a pessoa programa), depois se **trabalha para fora**, o **modelo de trabalho** e o **porte da empresa**. As habilidades vêm em seguida."

---

## Slide 10 · Como melhoramos o modelo (≈ 1 min)

> "Na primeira versão o modelo acertava uns **44%**. Então testamos o que poderia melhorar.
>
> **Ajustar os parâmetros** do Random Forest não mudou nada. **Trocar por Gradient Boosting** até piorou. **Só colocar mais dados**, a edição de 2023, também ficou nos 44%.
>
> O que funcionou foi dar ao modelo **informações que explicam salário**: se a pessoa trabalha para empresa de fora, se lidera equipe e o porte da empresa. Juntando isso com os dados de 2023, chegamos a **50%**.
>
> O último passo foi rever as faixas. O modelo confundia muito 'até 5 mil' com '5 a 10 mil'. Juntamos as duas e ficamos com **3 faixas do mesmo tamanho**. O acerto foi para **59%** na validação cruzada.
>
> A lição é que **dado bom e um problema bem definido pesam mais do que trocar de algoritmo**. E tem um limite: o salário é autodeclarado, então duas pessoas com o mesmo perfil podem ganhar muito diferente."

*Se perguntarem se juntar faixas não é 'trapaça':* "Seria, se o chute também subisse muito. Mas ele só foi de 35% para 38%, porque as 3 faixas têm quase o mesmo tamanho. A distância entre o modelo e o chute aumentou de 15 para 21 pontos. E o app continua mostrando uma estimativa em reais, então não perdemos detalhe para o usuário."

---

## Slide 11 · Demonstração do app (≈ 1 min 30 s)

> "Agora a parte prática. O modelo treinado foi salvo e é usado por um **app em Streamlit**, publicado no Render. É o mesmo que vocês abriram pelo QR code."

*Troque para a aba do app e faça ao vivo:*
1. Monte um perfil de aluno: **1 ano de experiência, graduação incompleta, Back-end, marque Python e SQL.**
2. Mostre a **faixa mais provável**, a **estimativa em reais** e a **chance de cada faixa**.
3. Mostre o **"O que estudar a seguir"**: "Segundo o modelo, essas habilidades são as que mais aumentariam a estimativa dele."
4. Ligue **"Informar mais detalhes"** e marque **"trabalha para empresa de fora"** para mostrar a estimativa subir.
5. Marque uma segunda área (ex.: **Dados e IA**) para mostrar o **comparativo entre áreas**.

> "E aí, quem caiu em qual faixa?"

*Ouça 1 ou 2 respostas da turma e volte para os slides.*

---

## Slide 12 · Indicadores qualitativos (≈ 1 min)

> "Para fechar o Canvas, os **indicadores qualitativos**.
>
> **O que o projeto entrega:** é **útil** para o estudante saber onde está e o que estudar; gera **engajamento**, como vocês viram testando pelo celular; e é **transparente**, porque mostra a chance de cada faixa e não só um número.
>
> **As limitações:** quem responde ao Stack Overflow costuma ganhar **acima da média nacional**, principalmente no início de carreira. O modelo **só serve para tecnologia**, não para agro, por exemplo. E de novo: **aprender uma skill não garante aumento**, porque ela costuma vir junto com experiência."

---

## Slide 13 · Perguntas (≈ 15 s, depois as perguntas)

> "Era isso! O notebook no Colab e o código estão no GitHub. Quem ainda não testou, o QR code continua aqui. **Alguma pergunta?**"

*Deixe este slide na tela durante as perguntas.*

---

## Perguntas que podem aparecer

**"Por que 57% de acerto é bom?"**
Porque o chute (sempre a faixa mais comum) acerta só 38%. No F1-macro a diferença é maior ainda: 0,57 contra 0,18. Além disso, quando o modelo erra, geralmente é por uma faixa só: pular uma faixa inteira acontece em só 7% dos casos.

**"Por que Random Forest ganhou?"**
Ele combina várias árvores de decisão e cada uma vota. Funciona bem com muitas colunas de 0 e 1, como as habilidades, e é menos sensível a ruído do que uma árvore sozinha.

**"Por que não regressão?"**
Dava para fazer, mas o salário informado tem muito ruído e muita variação. Prever uma faixa é mais estável e mais fácil de explicar para quem usa o app.

**"Os dados são confiáveis?"**
São de uma pesquisa grande e aberta, mas autodeclarada. Por isso corrigimos os salários mensais digitados no campo anual e removemos valores irreais. Mesmo assim, a amostra tende a ganhar acima da média nacional, e deixamos isso claro como limitação.

**"Como o app usa o modelo?"**
O notebook salva o pipeline inteiro (tratamento + modelo) num arquivo com joblib. O app em Streamlit carrega esse arquivo e, a cada clique, monta uma linha com as respostas e pede ao modelo a probabilidade de cada faixa.

**"Qual a diferença entre treino, teste e validação cruzada?"**
O treino é onde o modelo aprende. A validação cruzada, feita só no treino, serve para comparar os algoritmos de forma justa. O teste fica guardado até o fim e mede o desempenho em dados que o modelo nunca viu.
