# dados.py
# Aqui ficam só os DADOS do bot (textos, perguntas, lixeiras).
# Separar os dados do código deixa o bot.py mais limpo e fácil de explicar.

FATOS = [
    "🌡️ A temperatura média da Terra já subiu cerca de 1,2 °C desde a era industrial.",
    "🧊 O gelo do Ártico no verão está diminuindo cerca de 13% a cada década.",
    "🌊 O nível do mar subiu mais de 20 cm desde 1900, e continua subindo.",
    "🌳 As florestas absorvem uma parte enorme do CO₂ que a gente emite. Desmatar é perder esse 'filtro'.",
    "🏭 A queima de carvão, petróleo e gás é a maior causa do aquecimento global.",
    "🐄 A pecuária libera metano, um gás que esquenta o planeta muito mais que o CO₂ em pouco tempo.",
    "🔥 Ondas de calor, secas e enchentes estão ficando mais fortes e mais frequentes.",
    "☀️ A energia solar ficou muito mais barata nos últimos 10 anos e hoje é uma das mais baratas do mundo.",
]

DICAS = [
    "🚿 Tome banhos mais curtos: 5 minutos a menos economiza dezenas de litros de água.",
    "💡 Apague as luzes e tire os aparelhos da tomada quando não estiver usando.",
    "🚲 Para distâncias curtas, vá a pé, de bicicleta ou de transporte público.",
    "♻️ Separe o lixo reciclável do lixo comum.",
    "🥗 Diminua o desperdício de comida: compre só o que vai usar.",
    "🛍️ Leve sua própria sacola e garrafinha, e evite plástico descartável.",
    "🌱 Plante uma árvore ou cuide das plantas do seu bairro.",
]

# Cada pergunta é um dicionário com: a pergunta, as opções e a letra certa.
PERGUNTAS = [
    {
        "pergunta": "Qual é a maior causa do aquecimento global?",
        "opcoes": {"A": "Vulcões", "B": "Queima de combustíveis fósseis", "C": "O Sol", "D": "Os oceanos"},
        "certa": "B",
    },
    {
        "pergunta": "Qual destes gases mais contribui para o efeito estufa causado pelo ser humano?",
        "opcoes": {"A": "Oxigênio", "B": "Nitrogênio", "C": "Gás carbônico (CO₂)", "D": "Hélio"},
        "certa": "C",
    },
    {
        "pergunta": "O que acontece com o nível do mar quando o gelo das geleiras derrete?",
        "opcoes": {"A": "Sobe", "B": "Desce", "C": "Não muda", "D": "Congela"},
        "certa": "A",
    },
    {
        "pergunta": "Qual atitude ajuda a diminuir a emissão de gases?",
        "opcoes": {"A": "Deixar a luz acesa", "B": "Andar de bicicleta", "C": "Desmatar", "D": "Queimar lixo"},
        "certa": "B",
    },
    {
        "pergunta": "Qual destas é uma fonte de energia renovável?",
        "opcoes": {"A": "Carvão", "B": "Petróleo", "C": "Gás natural", "D": "Energia solar"},
        "certa": "D",
    },
]

# Cores das lixeiras de coleta seletiva no Brasil
LIXEIRAS = {
    "papel": "🔵 Lixeira **AZUL** (papel e papelão)",
    "papelao": "🔵 Lixeira **AZUL** (papel e papelão)",
    "plastico": "🔴 Lixeira **VERMELHA** (plástico)",
    "vidro": "🟢 Lixeira **VERDE** (vidro)",
    "metal": "🟡 Lixeira **AMARELA** (metal)",
    "lata": "🟡 Lixeira **AMARELA** (metal)",
    "organico": "🟤 Lixeira **MARROM** (orgânico: restos de comida)",
    "comida": "🟤 Lixeira **MARROM** (orgânico: restos de comida)",
}
