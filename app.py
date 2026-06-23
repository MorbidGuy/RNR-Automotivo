import streamlit as st
import pandas as pd
import datetime
import os
from fpdf import FPDF

# Configuração da página
st.set_page_config(page_title="Sistema Estética Automotiva", layout="wide")

# Caminhos dos arquivos de banco de dados local (CSV)
OS_FILE = "ordens_servico.csv"
PRECOS_FILE = "tabela_precos.csv"
CAIXA_FILE = "fluxo_caixa.csv"

# --- FUNÇÃO PARA GERAR PDF ESTILIZADO ---
def gerar_pdf_os(dados):
    pdf = FPDF()
    pdf.add_page()
    
    # Cabeçalho Estilizado
    pdf.set_fill_color(240, 240, 240)
    pdf.set_font("helvetica", "B", 18)
    pdf.cell(0, 15, f"{dados['estetica_nome'].upper()}", ln=True, align="C", fill=True)
    
    pdf.set_font("helvetica", "B", 10)
    pdf.cell(0, 8, f"ORÇAMENTO / ORDEM DE SERVIÇO Nº {dados['n_os']}", ln=True, align="C")
    pdf.ln(5)

    # Bloco Cliente e Veículo
    pdf.set_font("helvetica", "B", 12)
    pdf.cell(0, 10, "INFORMAÇÕES GERAIS", ln=True, border="B")
    pdf.set_font("helvetica", "", 10)
    
    col_w = 95
    pdf.cell(col_w, 8, f"CLIENTE: {dados['cliente']}", ln=False) 
    pdf.cell(col_w, 8, f"DATA: {dados['data']}", ln=True)
    pdf.cell(col_w, 8, f"VEÍCULO: {dados['veiculo']}", ln=False)
    pdf.cell(col_w, 8, f"PLACA: {dados['placa']}", ln=True)
    pdf.cell(col_w, 8, f"TEL: {dados['telefone']}", ln=False)
    pdf.cell(col_w, 8, f"KM: {dados['km']}", ln=True)
    pdf.ln(5)

    # Descrição Técnica
    pdf.set_font("helvetica", "B", 12)
    pdf.cell(0, 10, "DETALHAMENTO DOS SERVIÇOS", ln=True, border="B")
    pdf.set_font("helvetica", "", 10)
    pdf.multi_cell(0, 6, dados['detalhamento'])
    pdf.ln(5)

    # Fechamento Financeiro
    pdf.set_font("helvetica", "B", 12)
    pdf.cell(0, 10, "RESUMO FINANCEIRO", ln=True, border="B")
    pdf.set_font("helvetica", "B", 11)
    pdf.cell(0, 8, f"TOTAL GERAL: R$ {dados['total']:.2f}", ln=True, align="R")
    pdf.set_font("helvetica", "", 10)
    pdf.cell(0, 6, f"FORMA DE PAGAMENTO: {dados['forma_pag']}", ln=True, align="R")
    pdf.cell(0, 6, f"STATUS: {dados['status']}", ln=True, align="R")

    # Rodapé / Assinatura
    pdf.ln(20)
    pdf.line(60, pdf.get_y(), 150, pdf.get_y())
    pdf.set_font("helvetica", "I", 8)
    pdf.cell(0, 10, "Assinatura do Cliente / Responsável", ln=True, align="C")
    
    return pdf.output(dest='S').encode('latin-1')

# --- INICIALIZAÇÃO DOS ARQUIVOS (BANCO DE DADOS LOCAL) ---
if not os.path.exists(PRECOS_FILE):
    df_precos_ini = pd.DataFrame([
        {"Serviço": "Lavagem Simples", "Descrição": "Aspiração, limpeza rápida de painel e lavagem externa.", "Preço (R$)": 50.00},
        {"Serviço": "Lavagem Detalhada", "Descrição": "Limpeza de caixas de roda, detalhamento de emblemas e proteção de pintura.", "Preço (R$)": 180.00},
        {"Serviço": "Polimento Comercial", "Descrição": "Correção de riscos superficiais e realce de brilho.", "Preço (R$)": 350.00},
        {"Serviço": "Polimento Técnico", "Descrição": "Correção profunda de defeitos, eliminação de holografias.", "Preço (R$)": 600.00},
        {"Serviço": "Vitrificação (Pintura)", "Descrição": "Aplicação de revestimento cerâmico de alta durabilidade.", "Preço (R$)": 1200.00},
        {"Serviço": "Higienização Interna", "Descrição": "Limpeza profunda de bancos, teto, carpetes e painel.", "Preço (R$)": 250.00},
        {"Serviço": "Revitalização de Plásticos", "Descrição": "Restauração dos plásticos externos e internos esbranquiçados.", "Preço (R$)": 100.00},
    ])
    df_precos_ini.to_csv(PRECOS_FILE, index=False)

# Define all expected columns for df_caixa to ensure consistency
EXPECTED_CAIXA_COLUMNS = [
    "Nº O.S.", "Data Entrada", "Data Saída Prevista", "Nome Estética", "CNPJ/CPF Estética", "WhatsApp Estética",
    "Cliente", "CPF/CNPJ Cliente", "Telefone Cliente", "Email Cliente",
    "Veículo", "Placa", "Cor", "KM Atual",
    "Nível Tanque", "Itens Deixados", "Avarias Prévias",
    "Serviços Selecionados", "Scanner Valor", "Outros Descrição", "Outros Valor",
    "Subtotal Serviços", "Desconto", "Valor Total (R$)",
    "Status", "Forma de Pagamento", "Detalhamento"
]

if not os.path.exists(CAIXA_FILE):
    df_caixa_ini = pd.DataFrame(columns=EXPECTED_CAIXA_COLUMNS)
    df_caixa_ini.to_csv(CAIXA_FILE, index=False)

# Carregar dados
df_precos = pd.read_csv(PRECOS_FILE)
df_caixa = pd.read_csv(CAIXA_FILE)

# Ensure all expected columns exist in df_caixa, adding them if missing
for col in EXPECTED_CAIXA_COLUMNS:
    if col not in df_caixa.columns:
        df_caixa[col] = None # Add missing columns with None/NaN

# Ensure numeric columns are actually numeric and handle potential NaNs
numeric_cols = ["KM Atual", "Scanner Valor", "Outros Valor", "Subtotal Serviços", "Desconto", "Valor Total (R$)"]
for col in numeric_cols:
    if col in df_caixa.columns:
        df_caixa[col] = pd.to_numeric(df_caixa[col], errors='coerce').fillna(0.0)

# Save back the potentially updated df_caixa to ensure consistency after column checks
df_caixa.to_csv(CAIXA_FILE, index=False)

# --- NAVEGAÇÃO POR ABAS NO STREAMLIT ---
aba1, aba2, aba3 = st.tabs(["📋 Ordem de Serviço (O.S.)", "💰 Tabela de Preços e Serviços", "📊 Controle e Fluxo de Caixa"])

# =========================================================================
# ABA 1: ORDEM DE SERVIÇO
# =========================================================================
with aba1:
    st.header("Gerador de Ordem de Serviço")
    
    # Próximo número de O.S. automático
    next_os = len(df_caixa) + 1 if not df_caixa.empty else 1
    
    st.subheader("1. Cabeçalho & Datas")
    col1, col2, col3 = st.columns(3)
    with col1:
        estetica_nome = st.text_input("Nome da sua Estética", "RNR Estética Automotiva")
        cnpj_cpf_empresa = st.text_input("CNPJ / CPF da Empresa", "25.246.167/0001-68")
    with col2:
        os_num = st.text_input("O.S. Nº", f"{next_os:04d}", disabled=True)
        data_entrada = st.date_input("Data Entrada", datetime.date.today())
    with col3:
        wpp_empresa = st.text_input("Telefone / WhatsApp Empresa", "(47) 98478-6851")
        data_saida = st.date_input("Data Saída (Prevista)", datetime.date.today() + datetime.timedelta(days=1))

    st.markdown("---")
    st.subheader("2. Dados do Cliente e Veículo")
    col_cli1, col_cli2 = st.columns(2)
    with col_cli1:
        nome_cliente = st.text_input("Nome do Cliente")
        email_cliente = st.text_input("E-mail do Cliente")
        veiculo = st.text_input("Veículo (Modelo/Ano)", placeholder="Ex: Civic 2020")
        cor = st.text_input("Cor")
    with col_cli2:
        tel_cliente = st.text_input("Telefone Cliente")
        cpf_cliente = st.text_input("CPF/CNPJ Cliente")
        placa = st.text_input("Placa")
        km_atual = st.number_input("KM Atual", min_value=0, step=1)

    st.markdown("---")
    st.subheader("3. Checklist de Entrada")
    col_chk1, col_chk2 = st.columns(2)
    with col_chk1:
        nivel_tanque = st.radio("Nível do Tanque", ["Reserva", "1/4", "1/2", "3/4", "Cheio"], horizontal=True)
        st.write("**Itens Deixados:**")
        item_chave = st.checkbox("Chave Reserva")
        item_doc = st.checkbox("Documento")
        item_som = st.checkbox("Som")
        item_estepe = st.checkbox("Estepe")
    with col_chk2:
        avarias = st.text_area("Avarias Prévias", placeholder="Ex: Riscos no para-choque traseiro, batida de pedra no capô.")

    st.markdown("---")
    st.subheader("4. Serviços e Diagnóstico")
    
    # Seleção múltipla baseada na tabela de preços (Aba 2)
    servicos_selecionados = st.multiselect("Selecione os serviços que serão realizados:", df_precos["Serviço"].tolist())
    
    # Criar DataFrame temporário dos serviços selecionados para exibir o cálculo
    servicos_filtrados = df_precos[df_precos["Serviço"].isin(servicos_selecionados)].copy()
    
    if not servicos_filtrados.empty:
        st.write("**Serviços Adicionados:**")
        st.dataframe(servicos_filtrados[["Serviço", "Descrição", "Preço (R$)"]], width="stretch", hide_index=True)
        subtotal = servicos_filtrados["Preço (R$)"].sum()
    else:
        subtotal = 0.0

    st.markdown("---")
    st.subheader("5. Scanner, Outros e Detalhamento")
    col_add1, col_add2 = st.columns(2)
    with col_add1:
        scanner_valor = st.number_input("Scanner Automotivo (R$)", min_value=0.0, step=10.0, help="Valor do diagnóstico via scanner")
    with col_add2:
        outros_desc = st.text_input("4° Outros Serviços (Descrição)", placeholder="Ex: Higienização de ar condicionado")
        outros_valor = st.number_input("Valor Outros (R$)", min_value=0.0, step=5.0)

    # --- Lógica de Descrição Automática ---
    servicos_lista_texto = "\n".join([f"- {s}" for s in servicos_selecionados])
    extra_scanner = f"\n- Scanner Automotivo: R$ {scanner_valor:.2f}" if scanner_valor > 0 else ""
    extra_outros = f"\n- {outros_desc}: R$ {outros_valor:.2f}" if outros_valor > 0 and outros_desc else ""
    
    texto_sugerido = f"SERVIÇOS CONTRATADOS:\n{servicos_lista_texto}{extra_scanner}{extra_outros}\n\nOBSERVAÇÕES ADICIONAIS:\n"
    
    detalhes_servico = st.text_area("Descrição Detalhada (Preenchimento Automático)", value=texto_sugerido, height=200)

    st.markdown("---")
    st.subheader("6. Totais e Fechamento")
    col_tot1, col_tot2 = st.columns(2)
    with col_tot1:
        forma_pagamento = st.selectbox("Forma de Pagamento", ["Pix", "Dinheiro", "Cartão de Crédito", "Cartão de Débito"])
        status_pagamento = st.selectbox("Status Inicial", ["Pendente", "Pago"])
    with col_tot2:
        # Cálculo considerando os novos campos
        subtotal_com_extras = subtotal + scanner_valor + outros_valor
        if scanner_valor > 0 or outros_valor > 0:
            st.write(f"Serviços Base: R$ {subtotal:.2f}")
            st.write(f"Scanner: R$ {scanner_valor:.2f}")
            st.write(f"Outros: R$ {outros_valor:.2f}")
        
        st.markdown(f"**SUBTOTAL:** R$ {subtotal_com_extras:.2f}")
        desconto = st.number_input("Desconto (R$)", min_value=0.0, value=0.0, step=5.0)
        total_geral = max(0.0, subtotal_com_extras - desconto)
        st.markdown(f"### **TOTAL GERAL: R$ {total_geral:.2f}**")

    # Termo de Autorização solicitado
    st.markdown("---")
    st.caption("**Termo de Autorização e Retirada**")
    st.info("Autorização de Execução: Autorizo a realização dos serviços listados acima e o deslocamento do veículo para testes, se necessário. Estou ciente e de acordo com os valores e prazos estipulados.")
    
    # Botão para Salvar a O.S e alimentar o fluxo de caixa
    if st.button("💾 Salvar Ordem de Serviço e Lançar no Caixa"):
        if not nome_cliente or not veiculo:
            st.error("Por favor, preencha pelo menos o Nome do Cliente e o Veículo para salvar.")
        else:
            # Criar nova linha para o fluxo de caixa
            # Collect checklist items
            itens_deixados_list = []
            if item_chave: itens_deixados_list.append("Chave Reserva")
            if item_doc: itens_deixados_list.append("Documento")
            if item_som: itens_deixados_list.append("Som")
            if item_estepe: itens_deixados_list.append("Estepe")
            itens_deixados_str = ", ".join(itens_deixados_list) if itens_deixados_list else "Nenhum"

            nova_os = {
                "Nº O.S.": f"{next_os:04d}",
                "Data Entrada": data_entrada.strftime("%Y-%m-%d"), # Store full date
                "Data Saída Prevista": data_saida.strftime("%Y-%m-%d"),
                "Nome Estética": estetica_nome,
                "CNPJ/CPF Estética": cnpj_cpf_empresa,
                "WhatsApp Estética": wpp_empresa,
                "Cliente": nome_cliente,
                "CPF/CNPJ Cliente": cpf_cliente,
                "Telefone Cliente": tel_cliente,
                "Email Cliente": email_cliente,
                "Veículo": veiculo,
                "Placa": placa,
                "Cor": cor,
                "KM Atual": km_atual,
                "Nível Tanque": nivel_tanque,
                "Itens Deixados": itens_deixados_str,
                "Avarias Prévias": avarias,
                "Serviços Selecionados": ", ".join(servicos_selecionados), # Store as string
                "Scanner Valor": scanner_valor,
                "Outros Descrição": outros_desc,
                "Outros Valor": outros_valor,
                "Subtotal Serviços": subtotal, # Store the base subtotal
                "Desconto": desconto,
                "Valor Total (R$)": total_geral,
                "Status": status_pagamento,
                "Forma de Pagamento": forma_pagamento,
                "Detalhamento": detalhes_servico
            }
            
            # Append usando Pandas e salvando em CSV
            df_caixa = pd.concat([df_caixa, pd.DataFrame([nova_os])], ignore_index=True)
            df_caixa.to_csv(CAIXA_FILE, index=False)
            
            st.success(f"Ordem de Serviço Nº {next_os:04d} gravada e enviada para o Fluxo de Caixa com sucesso!")
            st.balloons()

            # Preparar dados para o PDF
            dados_os = {
                "estetica_nome": estetica_nome,
                "n_os": f"{next_os:04d}",
                "data": data_entrada.strftime("%d/%m/%Y"), # Use data_entrada for consistency
                "cliente": nome_cliente,
                "documento": cpf_cliente if cpf_cliente else "---",
                "telefone": tel_cliente,
                "veiculo": veiculo,
                "placa": placa if placa else "---",
                "cor": cor,
                "km": km_atual,
                "detalhamento": detalhes_servico,
                "total": total_geral,
                "forma_pag": forma_pagamento,
                "status": status_pagamento
            }

            pdf_output = gerar_pdf_os(dados_os)

            # Exibir uma prévia visual antes do download
            with st.expander("👁️ Visualizar Documento para o Cliente", expanded=True):
                st.info("O PDF foi gerado com sucesso e está pronto para download.")
                st.download_button(
                    label="📥 Baixar Orçamento / Nota (PDF)", 
                    data=pdf_output, 
                    file_name=f"OS_{next_os:04d}_{nome_cliente}.pdf", 
                    mime="application/pdf"
                )

# =========================================================================
# ABA 2: TABELA DE PREÇOS E SERVIÇOS
# =========================================================================
with aba2:
    st.header("Tabela de Preços e Serviços")
    st.markdown("Consulte ou altere os valores padrão praticados pela sua estética automotiva.")
    
    # Exibe como tabela dinâmica editável
    edited_df = st.data_editor(df_precos, num_rows="dynamic", width="stretch", key="editor_precos")
    
    if st.button("💾 Salvar Alterações de Preços"):
        edited_df.to_csv(PRECOS_FILE, index=False)
        st.success("Tabela de preços atualizada com sucesso! As alterações serão aplicadas nas próximas O.S.")

# =========================================================================
# ABA 3: CONTROLE E FLUXO DE CAIXA
# =========================================================================
with aba3:
    st.header("Controle e Fluxo de Caixa")
    st.markdown("Histórico de ordens de serviço finalizadas e status financeiro.")
    
    if df_caixa.empty:
        st.warning("Nenhum lançamento registrado no momento.")
    else:
        # Métricas rápidas usando Pandas
        total_faturado = df_caixa[df_caixa["Status"] == "Pago"]["Valor Total (R$)"].sum()
        total_pendente = df_caixa[df_caixa["Status"] == "Pendente"]["Valor Total (R$)"].sum()
        
        m1, m2 = st.columns(2)
        with m1:
            st.metric("Total Recebido (Pago)", f"R$ {total_faturado:.2f}")
        with m2:
            st.metric("Total a Receber (Pendente)", f"R$ {total_pendente:.2f}")
            
        st.markdown("---")
        
        # --- Funcionalidade de Pesquisa ---
        st.subheader("🔍 Filtrar Histórico")
        busca_cliente = st.text_input("Pesquisar por Cliente, Veículo, CPF/CNPJ ou Telefone", placeholder="Digite para filtrar...")

        df_para_mostrar = df_caixa.copy()
        if busca_cliente:
            # Filtra o dataframe ignorando maiúsculas/minúsculas
            df_para_mostrar = df_caixa[
                df_caixa["Cliente"].str.contains(busca_cliente, case=False, na=False) |
                df_caixa["Veículo"].str.contains(busca_cliente, case=False, na=False) |
                df_caixa["CPF/CNPJ Cliente"].str.contains(busca_cliente, case=False, na=False) |
                df_caixa["Telefone Cliente"].str.contains(busca_cliente, case=False, na=False)
            ]

        st.write("Você pode alterar o **Status** ou a **Forma de Pagamento** diretamente na tabela abaixo e salvar.")
        df_editavel = st.data_editor(
            df_para_mostrar,
            width="stretch",
            hide_index=True,
            key="caixa_data_editor", # Add a key for the data editor
            num_rows="dynamic"
        )
        
        # --- Ações para O.S. Selecionada ---
        st.markdown("---")
        st.subheader("📥 Gerar PDF de O.S. Registrada")
        if not df_editavel.empty:
            os_selecionada = st.selectbox("Selecione o Nº da O.S. para baixar o PDF:", options=df_editavel["Nº O.S."].unique())
            selected_os_data = df_editavel[df_editavel["Nº O.S."] == os_selecionada].iloc[0].to_dict()

            if st.button(f"📥 Preparar PDF da O.S. {selected_os_data['Nº O.S.']}"):
                # Tratamento seguro para a data (evita erro NaTType)
                raw_date = selected_os_data.get("Data Entrada")
                if pd.isna(raw_date): # Caso seja uma O.S. antiga, tenta a coluna "Data"
                    raw_date = selected_os_data.get("Data", datetime.date.today())
                
                data_dt = pd.to_datetime(raw_date, errors='coerce')
                data_formatada = data_dt.strftime("%d/%m/%Y") if pd.notna(data_dt) else datetime.date.today().strftime("%d/%m/%Y")

                pdf_dados_os = {
                    "estetica_nome": str(selected_os_data.get("Nome Estética", "RNR Estética Automotiva")),
                    "n_os": selected_os_data["Nº O.S."],
                    "data": data_formatada,
                    "cliente": selected_os_data["Cliente"],
                    "documento": selected_os_data.get("CPF/CNPJ Cliente", "---"),
                    "telefone": selected_os_data.get("Telefone Cliente", "---"),
                    "veiculo": selected_os_data["Veículo"],
                    "placa": selected_os_data.get("Placa", "---"),
                    "cor": selected_os_data.get("Cor", "---"),
                    "km": selected_os_data.get("KM Atual", 0),
                    "detalhamento": selected_os_data.get("Detalhamento", "Nenhum detalhamento fornecido."),
                    "total": selected_os_data["Valor Total (R$)"],
                    "forma_pag": selected_os_data["Forma de Pagamento"],
                    "status": selected_os_data["Status"]
                }
                
                pdf_output_on_demand = gerar_pdf_os(pdf_dados_os)
                st.download_button(
                    label=f"Clique para Baixar O.S. {selected_os_data['Nº O.S.']} (PDF)",
                    data=pdf_output_on_demand,
                    file_name=f"OS_{selected_os_data['Nº O.S.']}_{selected_os_data['Cliente']}.pdf",
                    mime="application/pdf"
                )
        
        st.markdown("---") # Separator for general actions
        
        col_caixa1, col_caixa2 = st.columns(2)
        with col_caixa1:
            if st.button("💾 Salvar Alterações no Fluxo"):
                # Ensure 'Nº O.S.' is treated as string for merging
                df_caixa['Nº O.S.'] = df_caixa['Nº O.S.'].astype(str)
                df_editavel['Nº O.S.'] = df_editavel['Nº O.S.'].astype(str)

                # Create a temporary index for merging
                df_caixa_temp = df_caixa.set_index("Nº O.S.")
                df_editavel_temp = df_editavel.set_index("Nº O.S.")
                
                # Update df_caixa with changes from df_editavel
                df_caixa_temp.update(df_editavel_temp)
                
                # Reset index and save
                df_caixa = df_caixa_temp.reset_index()
                
                # Re-apply numeric type conversion after update to ensure consistency
                for col in numeric_cols:
                    if col in df_caixa.columns:
                        df_caixa[col] = pd.to_numeric(df_caixa[col], errors='coerce').fillna(0.0)

                df_caixa.to_csv(CAIXA_FILE, index=False)
                st.success("Alterações salvas com sucesso!")
                st.rerun()
        with col_caixa2:
            # Download para Excel/CSV
            csv_data = df_caixa.to_csv(index=False, sep=';').encode('utf-8-sig') # Use df_caixa for full data download
            st.download_button(label="📊 Baixar Fluxo de Caixa (Excel)", data=csv_data, file_name="fluxo_caixa_jump_car.csv", mime="text/csv")
        
        if st.button("🗑️ Limpar Histórico do Caixa"):
            df_empty = pd.DataFrame(columns=EXPECTED_CAIXA_COLUMNS) # Use EXPECTED_CAIXA_COLUMNS
            df_empty.to_csv(CAIXA_FILE, index=False)
            st.rerun()