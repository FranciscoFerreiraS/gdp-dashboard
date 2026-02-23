from pathlib import Path

import pandas as pd
import streamlit as st

st.set_page_config(
    page_title='Ranking Nacional de Doadores',
    page_icon='🩸',
    layout='wide',
)


@st.cache_data
def load_donations_data() -> pd.DataFrame:
    """Carrega doações nacionais (Brasil) e prepara colunas de período."""

    data_file = Path(__file__).parent / 'data' / 'blood_donations.csv'
    df = pd.read_csv(data_file)

    df['data_doacao'] = pd.to_datetime(df['data_doacao'])
    df['ano'] = df['data_doacao'].dt.year
    df['mes'] = df['data_doacao'].dt.month
    df['periodo_mensal'] = df['data_doacao'].dt.to_period('M').astype(str)

    return df


def build_national_ranking(data: pd.DataFrame) -> pd.DataFrame:
    """Ranking nacional por quantidade de doações e recência."""

    ranking = (
        data.groupby('codigo_doador', as_index=False)
        .agg(
            total_doacoes=('data_doacao', 'count'),
            ultima_doacao=('data_doacao', 'max'),
        )
        .sort_values(
            by=['total_doacoes', 'ultima_doacao', 'codigo_doador'],
            ascending=[False, False, True],
        )
    )
    ranking['posicao'] = range(1, len(ranking) + 1)

    return ranking[['posicao', 'codigo_doador', 'total_doacoes', 'ultima_doacao']]


def render_registration_form() -> None:
    """Formulário inicial de cadastro/validação de identidade do doador."""

    st.subheader('Cadastro do doador (Brasil)')
    st.caption(
        'Envio de informações para validação de elegibilidade em campanhas com premiação mensal e anual.'
    )

    with st.form('cadastro_doador'):
        nome = st.text_input('Nome completo')
        codigo = st.text_input('Código do doador (identificador público no ranking)')

        col1, col2 = st.columns(2)
        with col1:
            documento = st.file_uploader(
                'Documento pessoal com foto (PDF/JPG/PNG)',
                type=['pdf', 'jpg', 'jpeg', 'png'],
            )
            selfie = st.file_uploader('Selfie para validação', type=['jpg', 'jpeg', 'png'])

        with col2:
            comprovante = st.file_uploader(
                'Comprovante de doação',
                type=['pdf', 'jpg', 'jpeg', 'png'],
            )
            aceite = st.checkbox('Declaro que os dados são verdadeiros e autorizo uso para campanhas.')

        submitted = st.form_submit_button('Enviar cadastro')

    if submitted:
        missing = []
        if not nome.strip():
            missing.append('nome completo')
        if not codigo.strip():
            missing.append('código do doador')
        if not documento:
            missing.append('documento pessoal com foto')
        if not selfie:
            missing.append('selfie')
        if not comprovante:
            missing.append('comprovante de doação')
        if not aceite:
            missing.append('aceite dos termos')

        if missing:
            st.error(f'Cadastro incompleto. Falta: {", ".join(missing)}.')
        else:
            st.success(
                f'Cadastro recebido para validação, {nome}. '
                f'O ranking público exibirá apenas o código: {codigo}.'
            )


donations_df = load_donations_data()

st.title('🩸 Ranking Nacional de Doadores de Sangue')
st.markdown('**Escopo atual:** somente Brasil, com identificação pública por **código do doador**.')

render_registration_form()

st.divider()

st.subheader('Painel de premiações')

col_a, col_b = st.columns(2)

with col_a:
    anos = sorted(donations_df['ano'].unique())
    ano_selecionado = st.selectbox('Ano da campanha', options=anos, index=len(anos) - 1)

with col_b:
    meses = sorted(donations_df[donations_df['ano'] == ano_selecionado]['mes'].unique())
    mes_selecionado = st.selectbox('Mês da premiação', options=meses, format_func=lambda m: f'{m:02d}')

base_ano = donations_df[donations_df['ano'] == ano_selecionado]
base_mes = base_ano[base_ano['mes'] == mes_selecionado]

ranking_anual = build_national_ranking(base_ano)
ranking_mensal = build_national_ranking(base_mes)

metric1, metric2, metric3 = st.columns(3)
metric1.metric('Doações no ano (Brasil)', f"{len(base_ano):,}".replace(',', '.'))
metric2.metric('Doações no mês (Brasil)', f"{len(base_mes):,}".replace(',', '.'))
metric3.metric('Doadores únicos no ano', f"{base_ano['codigo_doador'].nunique():,}".replace(',', '.'))

aba_mensal, aba_anual = st.tabs(['Premiação mensal', 'Premiação anual'])

with aba_mensal:
    st.caption('Ranking nacional mensal por número de doações. Desempate por doação mais recente.')
    st.dataframe(
        ranking_mensal.head(10),
        hide_index=True,
        use_container_width=True,
        column_config={
            'posicao': st.column_config.NumberColumn('Posição', format='%dº'),
            'codigo_doador': st.column_config.TextColumn('Código doador'),
            'total_doacoes': st.column_config.NumberColumn('Doações no mês'),
            'ultima_doacao': st.column_config.DateColumn('Última doação', format='DD/MM/YYYY'),
        },
    )

with aba_anual:
    st.caption('Ranking nacional anual por número de doações. Desempate por doação mais recente.')
    st.dataframe(
        ranking_anual.head(10),
        hide_index=True,
        use_container_width=True,
        column_config={
            'posicao': st.column_config.NumberColumn('Posição', format='%dº'),
            'codigo_doador': st.column_config.TextColumn('Código doador'),
            'total_doacoes': st.column_config.NumberColumn('Doações no ano'),
            'ultima_doacao': st.column_config.DateColumn('Última doação', format='DD/MM/YYYY'),
        },
    )

st.divider()
st.markdown(
    """
### Regras implementadas nesta versão
- Ranking **nacional (Brasil)**.
- Exibição pública apenas de **código do doador**.
- Estrutura para campanhas de **premiação mensal e anual**.

> Observação: os uploads do cadastro são demonstrativos (ainda sem persistência em banco e sem fluxo de aprovação).
"""
)
