"""Empresas, vagas e movimentações fictícias para demonstração."""

LOCAL = "Jaraguá do Sul, SC"

VAGAS = [
    {
        "cargo": "Estágio em Front-end", "empresa": "Vértice Labs",
        "local": LOCAL, "modalidade": "Híbrido",
        "descricao": "Crie telas responsivas e componentes para uma plataforma de ensino.",
        "atividades": "Implementar telas em React e testar a navegação por teclado.",
        "requisitos": "Conhecimentos básicos de HTML, CSS e JavaScript.",
        "diferenciais": "Projetos pessoais com React.",
        "jornada": "6 horas por dia", "bolsa": "R$ 1.650 por mês", "prazo": "18/01/2027",
    },
    {
        "cargo": "Estágio em Back-end", "empresa": "Orbe Sistemas",
        "local": LOCAL, "modalidade": "Presencial",
        "descricao": "Desenvolva APIs em Python para integrar pedidos e controlar estoques.",
        "atividades": "Criar rotas no Django e escrever testes de integração.",
        "requisitos": "Lógica de programação e Python.",
        "jornada": "Das 13h às 18h", "bolsa": "R$ 1.500 por mês", "prazo": "22/01/2027",
    },
    {
        "cargo": "Estágio em QA", "empresa": "Trama Digital",
        "local": LOCAL, "modalidade": "Remoto",
        "descricao": "Teste aplicativos e ajude a equipe a encontrar falhas antes de cada versão.",
        "atividades": "Executar cenários de teste e documentar erros.",
        "requisitos": "Noções de desenvolvimento web.",
        "diferenciais": "Experiência acadêmica com automação de testes.",
        "jornada": "4 horas por dia", "prazo": "30/01/2027",
    },
    {
        "cargo": "Estágio em Dados", "empresa": "Lume Analítica",
        "local": LOCAL, "modalidade": "Híbrido",
        "descricao": "Prepare dados de produção para relatórios de desempenho industrial.",
        "atividades": "Revisar planilhas e criar consultas SQL.",
        "requisitos": "SQL básico.", "jornada": "5 horas por dia", "bolsa": "R$ 1.400 por mês",
    },
]

# A primeira entrada do histórico é a movimentação mais recente.
CANDIDATURAS = [
    {
        "cargo": "Estágio em Full Stack", "empresa": "Nexo Vale",
        "local": LOCAL, "modalidade": "Híbrido",
        "atividades": "Manter o portal de clientes e integrar APIs.",
        "requisitos": "JavaScript e Git.", "jornada": "6 horas por dia",
        "historico": [("14 dez", "Entrevista agendada"), ("10 dez", "Currículo enviado")],
    },
    {
        "cargo": "Estágio em Mobile", "empresa": "Pico Apps",
        "local": LOCAL, "modalidade": "Remoto",
        "atividades": "Implementar formulários em Flutter.",
        "requisitos": "Programação orientada a objetos.", "bolsa": "R$ 1.600 por mês",
        "historico": [("12 dez", "Teste técnico recebido"), ("08 dez", "Currículo enviado")],
    },
    {
        "cargo": "Estágio em DevOps", "empresa": "Brisa Cloud",
        "local": LOCAL, "modalidade": "Presencial",
        "atividades": "Automatizar a execução de testes.",
        "requisitos": "Comandos básicos de Linux.", "diferenciais": "Docker.",
        "historico": [("11 dez", "Currículo em análise"), ("06 dez", "Currículo enviado")],
    },
    {
        "cargo": "Estágio em Python", "empresa": "Arco Sul Tech",
        "local": LOCAL, "modalidade": "Híbrido",
        "atividades": "Criar scripts de importação de dados.",
        "requisitos": "Python básico.", "jornada": "Das 8h às 12h",
        "historico": [("09 dez", "Currículo enviado")],
    },
]
