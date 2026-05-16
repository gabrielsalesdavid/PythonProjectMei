import streamlit as st

# --- CONFIGURAÇÃO DA INTERFACE ---
st.set_page_config(
    page_title="Facilitador de Emissão DAS",
    page_icon="📲",
    layout="centered"
)

# Link Oficial do Governo (Simples Nacional)
LINK_LOGIN = "https://www8.receita.fazenda.gov.br/SimplesNacional/Aplicacoes/ATSPO/pgmei.app/Identificacao"

# --- CABEÇALHO ---
st.title("📲 Guia Autônomo de Emissão - DAS MEI")
st.write(
    "Este aplicativo é um facilitador de navegação. "
    "Abaixo, você encontrará o botão de acesso direto ao sistema do governo e o mapa passo a passo "
    "para concluir o download do seu PDF com total segurança."
)

st.markdown("---")

# --- BOTÃO PRINCIPAL DE DIRECIONAMENTO ---
st.subheader("🚀 Passo Inicial: Abrir o Portal")
st.write(
    "Clique no botão abaixo. O sistema abrirá a página oficial da Receita Federal em uma nova aba "
    "do seu navegador. Mantenha esta tela do assistente aberta para acompanhar as instruções."
)

# Botão de redirecionamento nativo (Universal para Mobile e Desktop)
st.link_button(
    "🌐 Ir para o Site do Governo (Simples Nacional)",
    LINK_LOGIN,
    use_container_width=True,
    type="primary"
)

st.markdown("---")

# --- CENTRAL DE ORIENTAÇÃO INTERATIVA (MAPA DE CLIQUES) ---
st.subheader("📋 Mapa de Navegação Guiada")
st.write("Abra a página do governo pelo botão acima e siga os passos clicando nas abas abaixo:")

# Criação de abas dinâmicas para o passo a passo
aba1, aba2, aba3, aba4 = st.tabs([
    "🔑 1. Login",
    "🍔 2. Menu Hambúrguer",
    "📅 3. Período",
    "📥 4. Download"
])

with aba1:
    st.markdown("### Na tela inicial do Governo:")
    st.info("1. Digite os **14 números do seu CNPJ** no campo indicado.")
    st.info("2. Resolva o **desafio visual (CAPTCHA)** digitando as letras/números correspondentes.")
    st.info("3. Clique no botão **'Continuar'** para acessar o painel.")

with aba2:
    st.markdown("### Acessando as Opções (Foco em Celular):")
    st.warning("📱 **Se estiver no celular:** Clique no **Menu Hambúrguer (botão com três listras horizontais ☰)** localizado no topo da tela para abrir as opções escondidas.")
    st.info("1. Com o menu aberto (ou na barra lateral se estiver no computador), procure as opções de serviço.")
    st.info("2. Clique na opção: **'Emitir Guia de Pagamento (DAS)'**.")

with aba3:
    st.markdown("### Seleção do Ano e Mês:")
    st.info("1. No campo 'Ano-Calendário', escolha o **ano atual**.")
    st.info("2. Clique no botão **'OK'** para carregar os meses.")
    st.info("3. Na tabela, marque o quadradinho (**checkbox**) referente ao mês que você deseja pagar.")

with aba4:
    st.markdown("### Finalizando o Download:")
    st.success("1. Role a tela até o final da tabela e clique no botão **'Gerar DAS'**.")
    st.success("2. **Pronto!** O arquivo `.pdf` será baixado de forma automática direto na pasta padrão de **Downloads** do seu dispositivo.")

# --- RODAPÉ ---
st.markdown("---")
st.caption(
    "🔒 **Privacidade:** Sua segurança em primeiro lugar. Nossos servidores não têm acesso ao que você digita "
    "no portal do governo. O processo é direto entre você e a Receita Federal."
)