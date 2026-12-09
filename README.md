# 💰 Quanto valem suas skills?

Modelo de classificação que estima a **faixa de salário mensal (R$)** de um perfil de tecnologia no Brasil,
a partir das habilidades, da experiência e do perfil profissional. Dados: *Stack Overflow Developer Survey* 2023, 2024 e 2025.

## Arquivos

| Arquivo | O que é |
|---|---|
| `modelo_salario_ti_brasil.ipynb` | Notebook (Colab) com o pipeline completo: dados → limpeza → EDA → 7 modelos → avaliação → modelo salvo |
| `modelo_salario.joblib` | Modelo treinado (gerado pelo notebook) |
| `app.py` | App Streamlit que consome o modelo |
| `requirements.txt` | Bibliotecas do app |
| `gerar_qrcode.py` | Gera o QR code com o link do app |
| `roteiro_slides.md` | Roteiro da apresentação seguindo o Canvas |

## 1. Rodar o notebook no Colab

1. Acesse [colab.research.google.com](https://colab.research.google.com) → **Arquivo → Fazer upload de notebook** → escolha `modelo_salario_ti_brasil.ipynb`.
2. **Ambiente de execução → Executar tudo.** O notebook baixa os dados sozinho (~300 MB, leva 1–2 min).
3. No final, ele baixa o `modelo_salario.joblib` para o seu computador.
4. Para entregar: **Compartilhar → Qualquer pessoa com o link → Leitor** e copie o link.

## 2. Testar o app no computador

```bash
pip install -r requirements.txt
streamlit run app.py
```

## 3. Publicar o app (grátis) e gerar o QR code

1. Crie um repositório **público** no GitHub e envie: `app.py`, `requirements.txt`, `modelo_salario.joblib` e a pasta `.streamlit`
   (pode enviar pelo próprio site do GitHub, em *Add file → Upload files*).
2. Acesse [share.streamlit.io](https://share.streamlit.io), entre com o GitHub e clique em **Create app**.
3. Escolha o repositório, branch `main`, arquivo `app.py` → **Deploy**. Em ~2 minutos sai um link do tipo
   `https://quanto-valem-suas-skills.streamlit.app` (dá para escolher o nome em *App URL*).
4. Gere o QR code:
   ```bash
   pip install "qrcode[pil]"
   python gerar_qrcode.py https://SEU-APP.streamlit.app
   ```
   Coloque o `qrcode_app.png` no slide.

### Alternativa: publicar no Render

1. Envie para o GitHub os mesmos arquivos **mais o `render.yaml`**.
2. Em [render.com](https://render.com), entre com o GitHub → **New → Blueprint** → escolha o repositório → **Apply**.
   O Render lê o `render.yaml` e configura tudo sozinho.
   - Se preferir manual (**New → Web Service**): *Build Command* `pip install -r requirements.txt` e
     *Start Command* `streamlit run app.py --server.port $PORT --server.address 0.0.0.0 --server.headless true`,
     plano **Free**, e a variável de ambiente `PYTHON_VERSION` = `3.12.7`.
3. O link sai no formato `https://quanto-valem-suas-skills.onrender.com`. Gere o QR code com ele.

> ⚠️ No plano grátis do Render, o app **dorme após 15 min sem acesso** e leva ~1 min para acordar.
> Abra o link logo antes de mostrar o QR code, senão a turma vai ver uma tela carregando.

> **Dica para o dia:** abra o app uns 10 minutos antes da apresentação. Apps gratuitos "dormem" quando
> ninguém usa e levam ~30 s para acordar.

> **Se retreinar o modelo:** o app exige `scikit-learn==1.6.1`, a mesma versão do notebook. A primeira célula
> do notebook já instala essa versão. Não troque uma sem trocar a outra.
