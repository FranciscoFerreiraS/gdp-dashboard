# 🩸 Ranking Nacional de Doadores de Sangue (Brasil)

Aplicação Streamlit para campanhas de incentivo à doação com foco em:

- ranking nacional por **código do doador**,
- premiações **mensais** e **anuais**,
- etapa inicial de cadastro com envio de documentos.

## Funcionalidades atuais

- Formulário de cadastro com:
  - nome completo,
  - código do doador,
  - documento pessoal com foto,
  - selfie,
  - comprovante de doação.
- Ranking nacional mensal (Top 10) por número de doações.
- Ranking nacional anual (Top 10) por número de doações.
- Critério de desempate por data da última doação.
- Base exemplo em `data/blood_donations.csv`.

## Observações

- O ranking público exibe somente o **código do doador**.
- Nesta versão, os uploads são demonstrativos e ainda não persistem em banco.

## Como rodar localmente

1. Instale as dependências

   ```bash
   pip install -r requirements.txt
   ```

2. Execute a aplicação

   ```bash
   streamlit run streamlit_app.py
   ```

## Publicar no Streamlit Community Cloud

1. Suba este projeto para um repositório no GitHub.
2. Acesse https://share.streamlit.io/ e clique em **New app**.
3. Configure:
   - **Repository**: seu repositório
   - **Branch**: branch principal (ex.: `main`)
   - **Main file path**: `streamlit_app.py`
4. Clique em **Deploy**.

Após o deploy, você terá uma URL pública no formato `https://<nome-do-app>.streamlit.app`.
