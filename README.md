# 💰 Quanto valem suas skills?

Modelo de classificação que estima a **faixa de salário mensal (R$)** de um perfil de tecnologia no Brasil
a partir das habilidades, da experiência e do perfil profissional.

**App no ar:** https://quanto-valem-suas-skills.onrender.com

Trabalho final de Ciência de Dados · Caio Diogenes, Leandro Eloi e Luis Firmino · dezembro de 2026

## O projeto

| Item do Canvas | Resumo |
|---|---|
| **Problema** | Classificação multiclasse: prever em qual de **3 faixas** de salário mensal o perfil está: até R\$ 10 mil · R\$ 10 a 20 mil · acima de R\$ 20 mil |
| **Dados** | *Stack Overflow Developer Survey* 2023, 2024 e 2025 (licença ODbL), filtrada para o Brasil: **2.428 profissionais** depois da limpeza |
| **Solução** | Pipeline do scikit-learn comparando 6 algoritmos vistos em aula (Regressão Logística, KNN, SVM, Árvore de Decisão, Random Forest e MLP) e um app Streamlit que consome o melhor modelo |
| **Indicadores** | Utilidade (mostra o que estudar), engajamento (a turma testa pelo QR code) e transparência (mostra a chance de cada faixa e as limitações) |

**Entrada do modelo:** anos de experiência, escolaridade, área, modelo de trabalho, 44 habilidades
(linguagens, bancos de dados, nuvem e frameworks) e, opcionalmente, idade, anos programando, se trabalha
para empresa de fora, vínculo (CLT ou PJ), porte da empresa e se lidera equipe.

## Resultado

Modelo escolhido: **Random Forest**, avaliado em 20% dos dados que ele nunca viu.

| Métrica | Modelo | Chute (sempre a faixa mais comum) |
|---|---|---|
| Acerto da faixa exata | **57%** | 38% |
| F1-macro | **0,57** | 0,18 |
| Erros graves (pular uma faixa inteira) | **7%** | 27% |

O acerto subiu de cerca de 44% na primeira versão para 59% na validação cruzada. O que ajudou foi juntar a
edição de 2023, criar variáveis de perfil e usar 3 faixas equilibradas. Trocar de algoritmo (Gradient
Boosting, CatBoost, stacking) não ajudou. A tabela completa está na seção 6.1 do notebook.

**Limitações:** o salário é informado pela própria pessoa, e quem responde à pesquisa tende a ganhar acima
da média nacional, principalmente no início de carreira. O modelo só vale para tecnologia e mostra
correlação, não causa.

## Arquivos

| Arquivo | O que é |
|---|---|
| `modelo_salario_ti_brasil.ipynb` | Notebook (Colab) com o pipeline completo: dados → limpeza → EDA → modelos → avaliação → modelo salvo |
| `modelo_salario.joblib` | Modelo treinado e metadados usados pelo app (gerado pelo notebook) |
| `app.py` | App Streamlit que consome o modelo |
| `.streamlit/config.toml` | Tema do app |
| `requirements.txt` | Bibliotecas do app |
| `render.yaml` | Configuração da hospedagem no Render |
| `gerar_qrcode.py` | Gera o QR code com o link do app |

## Rodar o notebook no Colab

1. Acesse [colab.research.google.com](https://colab.research.google.com) → **Arquivo → Fazer upload de notebook** → escolha `modelo_salario_ti_brasil.ipynb`.
2. **Ambiente de execução → Executar tudo.** O notebook baixa os dados sozinho (~450 MB, leva alguns minutos).
3. No final, ele baixa o `modelo_salario.joblib` para o seu computador.

## Rodar o app no computador

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Publicação no Render

O app é publicado no [Render](https://render.com) pelo `render.yaml` (**New → Blueprint** → escolha o repositório → **Apply**).
Cada envio para a branch `main` gera uma nova versão automaticamente.

> ⚠️ No plano grátis, o app **dorme após 15 min sem acesso** e leva até 1 minuto para acordar.
> Abra o link um pouco antes de mostrar o QR code.

Para gerar o QR code:

```bash
pip install "qrcode[pil]"
python gerar_qrcode.py   # usa o link do Render; para outro link, passe-o como argumento
```

> **Se retreinar o modelo:** o app exige `scikit-learn==1.6.1`, a mesma versão do notebook. A primeira célula
> do notebook já instala essa versão. Não troque uma sem trocar a outra.
