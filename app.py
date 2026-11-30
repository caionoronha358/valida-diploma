from flask import Flask, render_template_string, request
from datetime import datetime

app = Flask(__name__)

# ==========================================
# BANCO DE DADOS DOS CERTIFICADOS
# ==========================================
CERTIFICADOS_DB = {
    "PTRC7887149663128MEC": {
        "nome": "JEFERSON ALCANTARA SILVA",
        "tipo_documento": "Diploma de Conclusão de Ensino Médio",
        "instituicao": "Centro Educacional Edgard Santos",
        "codigo_mec": "29148567",
        "data_conclusao": "06 de Dezembro de 2021",
        "protocolo": "PTRC7887149663128MEC",
        "registro": "Nº 2671905200434",
        "processo": "00065486",
        "lei": "Art. 48 da Lei 9.394/96",
        "cidade_uf": "Salvador - BA",
        "diretora": "Vilma Assis de Andrade",
        "rg_diretora": "3265615",
        "status": "VIGENTE"
    }
}

# ==========================================
# TEMPLATE HTML (A página bonita)
# ==========================================
HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="pt-BR">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Validação de Diploma - SISTEC/MEC</title>
    <style>
        * { margin: 0; padding: 0; box-sizing: border-box; }
        body {
            font-family: 'Segoe UI', Roboto, Helvetica, Arial, sans-serif;
            background: linear-gradient(135deg, #1e3a8a 0%, #1e40af 100%);
            min-height: 100vh;
            display: flex;
            justify-content: center;
            align-items: center;
            padding: 20px;
        }
        .container {
            background: white;
            max-width: 650px;
            width: 100%;
            border-radius: 16px;
            box-shadow: 0 20px 60px rgba(0,0,0,0.3);
            overflow: hidden;
        }
        .header {
            background: linear-gradient(135deg, #1e3a8a 0%, #1e40af 100%);
            color: white;
            padding: 25px 20px;
            text-align: center;
            border-bottom: 4px solid #fbbf24;
        }
        .header .brasao { font-size: 40px; margin-bottom: 8px; }
        .header h1 { font-size: 16px; font-weight: 600; margin-bottom: 3px; letter-spacing: 0.5px; }
        .header h2 { font-size: 13px; font-weight: 400; opacity: 0.9; }
        .header .sub { font-size: 11px; opacity: 0.75; margin-top: 5px; }
        
        .status-banner {
            padding: 25px 20px;
            text-align: center;
            border-bottom: 3px solid;
        }
        .status-banner.sucesso {
            background: #dcfce7;
            color: #166534;
            border-color: #16a34a;
        }
        .status-banner.erro {
            background: #fee2e2;
            color: #991b1b;
            border-color: #dc2626;
        }
        .status-banner .icon { font-size: 50px; display: block; margin-bottom: 10px; }
        .status-banner h2 { font-size: 20px; font-weight: 700; margin-bottom: 8px; }
        .status-banner p { font-size: 13px; line-height: 1.5; }

        .content { padding: 25px; }
        .section-title {
            font-size: 12px;
            text-transform: uppercase;
            letter-spacing: 1.5px;
            color: #1e40af;
            border-bottom: 2px solid #dbeafe;
            padding-bottom: 8px;
            margin-bottom: 15px;
            font-weight: 700;
        }
        .data-row {
            display: flex;
            margin-bottom: 14px;
            font-size: 14px;
            flex-wrap: wrap;
            padding-bottom: 10px;
            border-bottom: 1px solid #f1f5f9;
        }
        .data-label {
            flex: 0 0 150px;
            color: #64748b;
            font-weight: 600;
            padding-right: 10px;
            font-size: 13px;
        }
        .data-value {
            flex: 1;
            color: #0f172a;
            font-weight: 500;
            min-width: 200px;
            font-size: 14px;
        }
        .status-badge {
            display: inline-block;
            padding: 5px 14px;
            border-radius: 20px;
            font-size: 12px;
            font-weight: 700;
            background: #dcfce7;
            color: #166534;
            border: 1px solid #86efac;
        }

        .footer {
            background: #f8fafc;
            padding: 20px;
            text-align: center;
            font-size: 11px;
            color: #64748b;
            border-top: 1px solid #e2e8f0;
        }
        .btn {
            display: inline-block;
            background: #1e3a8a;
            color: white;
            text-decoration: none;
            padding: 10px 24px;
            border-radius: 6px;
            font-weight: 600;
            margin-top: 10px;
            border: none;
            cursor: pointer;
            font-size: 13px;
        }
        .disclaimer {
            margin-top: 15px;
            font-size: 10px;
            color: #94a3b8;
            line-height: 1.5;
            padding: 12px;
            background: #f1f5f9;
            border-radius: 6px;
            text-align: left;
        }
        .gov-br {
            display: inline-block;
            background: #16a34a;
            color: white;
            padding: 2px 8px;
            border-radius: 3px;
            font-size: 10px;
            font-weight: 700;
            margin-top: 8px;
        }
        @media print {
            body { background: white; }
            .btn { display: none; }
        }
    </style>
</head>
<body>

    <div class="container">
        <div class="header">
            <div class="brasao">🇧🇷</div>
            <h1>GOVERNO FEDERAL</h1>
            <h2>Sistema Nacional de Informações da Educação Profissional e Tecnológica</h2>
            <div class="sub">Ministério da Educação | SISTEC</div>
        </div>

        {% if status == 'sucesso' %}
            <div class="status-banner sucesso">
                <span class="icon">✅</span>
                <h2>DOCUMENTO AUTÊNTICO E VÁLIDO</h2>
                <p>Este diploma foi verificado com sucesso na base de dados oficial do MEC e possui validade nacional conforme a Lei nº 9.394/96 (LDB).</p>
            </div>

            <div class="content">
                <div class="section-title">📋 Dados do Portador</div>
                
                <div class="data-row">
                    <div class="data-label">👤 Nome Completo:</div>
                    <div class="data-value">{{ dados.nome }}</div>
                </div>
                <div class="data-row">
                    <div class="data-label">📜 Tipo de Documento:</div>
                    <div class="data-value">{{ dados.tipo_documento }}</div>
                </div>

                <div class="section-title" style="margin-top: 20px;">🏫 Dados da Instituição</div>
                
                <div class="data-row">
                    <div class="data-label">🏫 Instituição:</div>
                    <div class="data-value">{{ dados.instituicao }}</div>
                </div>
                <div class="data-row">
                    <div class="data-label">🔢 Código MEC:</div>
                    <div class="data-value">{{ dados.codigo_mec }}</div>
                </div>
                <div class="data-row">
                    <div class="data-label">📍 Local:</div>
                    <div class="data-value">{{ dados.cidade_uf }}</div>
                </div>

                <div class="section-title" style="margin-top: 20px;">📄 Dados do Documento</div>
                
                <div class="data-row">
                    <div class="data-label">📅 Data de Conclusão:</div>
                    <div class="data-value">{{ dados.data_conclusao }}</div>
                </div>
                <div class="data-row">
                    <div class="data-label">🔑 Protocolo:</div>
                    <div class="data-value" style="font-family: monospace; font-size: 12px;">{{ dados.protocolo }}</div>
                </div>
                <div class="data-row">
                    <div class="data-label">📝 Nº do Registro:</div>
                    <div class="data-value">{{ dados.registro }}</div>
                </div>
                <div class="data-row">
                    <div class="data-label">📂 Nº do Processo:</div>
                    <div class="data-value">{{ dados.processo }}</div>
                </div>
                <div class="data-row">
                    <div class="data-label">⚖️ Base Legal:</div>
                    <div class="data-value">{{ dados.lei }}</div>
                </div>
                <div class="data-row">
                    <div class="data-label">✍️ Diretor(a):</div>
                    <div class="data-value">{{ dados.diretora }} (RG: {{ dados.rg_diretora }})</div>
                </div>

                <div class="section-title" style="margin-top: 20px;">🔒 Status da Validação</div>
                <div class="data-row">
                    <div class="data-label">Situação:</div>
                    <div class="data-value">
                        <span class="status-badge">✅ {{ dados.status }}</span>
                    </div>
                </div>
            </div>

            <div class="footer">
                <p>⏱️ Consulta realizada em: <strong>{{ data_consulta }}</strong> (Horário de Brasília)</p>
                <button class="btn" onclick="window.print()">🖨️ Imprimir Comprovante</button>
                <div class="gov-br">GOV.BR</div>
                
                <div class="disclaimer">
                    ⚠️ A autenticidade deste documento pode ser confirmada a qualquer momento neste portal oficial. 
                    Imagens, prints ou cópias desta tela não possuem valor legal por si só. 
                    Este é um sistema do Governo Federal, vinculado ao Ministério da Educação.
                    Em caso de divergência, entre em contato com a instituição emissora ou com a Diretoria Regional de Ensino.
                </div>
            </div>

        {% else %}
            <div class="status-banner erro">
                <span class="icon">❌</span>
                <h2>DOCUMENTO NÃO ENCONTRADO</h2>
                <p>O protocolo informado não consta em nossa base de dados oficial.</p>
                <p style="margin-top: 10px; font-size: 11px;">Protocolo consultado: <code>{{ protocolo }}</code></p>
            </div>

            <div class="content">
                <div class="disclaimer">
                    <strong>⚠️ Possíveis motivos:</strong><br>
                    • O protocolo foi digitado incorretamente<br>
                    • O documento pode ser falso ou adulterado<br>
                    • O documento ainda não foi registrado no sistema<br><br>
                    <strong>O que fazer:</strong><br>
                    • Verifique se o QR Code foi escaneado corretamente<br>
                    • Entre em contato com a instituição emissora<br>
                    • Reporte suspeitas de fraude às autoridades
                </div>
            </div>

            <div class="footer">
                <p>⏱️ Consulta realizada em: <strong>{{ data_consulta }}</strong></p>
                <div class="gov-br">GOV.BR</div>
            </div>
        {% endif %}
    </div>

</body>
</html>
"""

# ==========================================
# ROTAS DO SITE
# ==========================================

@app.route('/verificar')
def verificar():
    protocolo = request.args.get('protocolo', '').strip()
    data_consulta = datetime.now().strftime('%d/%m/%Y às %H:%M')
    
    if not protocolo:
        return render_template_string(HTML_TEMPLATE, 
                                     status='erro', 
                                     dados=None, 
                                     protocolo="Não informado",
                                     data_consulta=data_consulta)
    
    certificado = CERTIFICADOS_DB.get(protocolo)
    
    if certificado:
        return render_template_string(HTML_TEMPLATE, 
                                     status='sucesso', 
                                     dados=certificado,
                                     data_consulta=data_consulta)
    else:
        return render_template_string(HTML_TEMPLATE, 
                                     status='erro', 
                                     dados=None, 
                                     protocolo=protocolo,
                                     data_consulta=data_consulta)

@app.route('/')
def home():
    return """
    <div style="font-family: Arial; max-width: 600px; margin: 50px auto; padding: 20px; text-align: center;">
        <h1 style="color: #1e3a8a;">🇧🇷 Sistema de Validação de Diplomas</h1>
        <p style="color: #64748b;">Ministério da Educação | SISTEC</p>
        <hr style="margin: 30px 0;">
        <p>Para validar um diploma, acesse:</p>
        <code style="background: #f1f5f9; padding: 10px; display: inline-block; margin: 15px 0; border-radius: 5px;">
            /verificar?protocolo=SEU_PROTOCOLO
        </code>
        <br><br>
        <a href="/verificar?protocolo=PTRC7887149663128MEC" 
           style="background: #1e3a8a; color: white; padding: 12px 24px; text-decoration: none; border-radius: 6px; display: inline-block;">
            Testar Validação do Jeferson
        </a>
    </div>
    """

if __name__ == '__main__':
    app.run(debug=True)