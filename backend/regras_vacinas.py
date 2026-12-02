
# -*- coding: utf-8 -*-

# ==========================================================
# IMUNIZA CAMACARI
# SISTEMA DE APOIO A AVALIACAO VACINAL INFANTIL
# CALENDARIO NACIONAL DE VACINACAO - 2026
# ==========================================================

VERSAO_NORMATIVA = "2026"
VERSAO_SISTEMA = "2.0-dev"
VALIDADO_PARA_USO_ASSISTENCIAL = False

FONTE_NORMATIVA = (
    "Instrucao Normativa do Calendario "
    "Nacional de Vacinacao - 2026"
)

# ==========================================================
# ESTRUTURA ANTIGA - COMPATIBILIDADE TEMPORARIA
# NAO UTILIZAR PARA NOVAS DECISOES VACINAIS
# ==========================================================

VACINAS = {
    "BCG": {
        "doses_previstas": [0],
        "idade_min": 0,
        "idade_max": 59,
    },
    "Hepatite B": {
        "doses_previstas": [0],
        "idade_min": 0,
        "idade_max": 0,
    },
    "Pentavalente": {
        "doses_previstas": [2, 4, 6],
        "idade_min": 2,
        "idade_max": 72,
    },
    "VIP": {
        "doses_previstas": [2, 4, 6],
        "idade_min": 2,
        "idade_max": 72,
    },
    "Rotavírus": {
        "doses_previstas": [2, 4],
        "idade_min": 2,
        "idade_max": 7,
    },
    "Pneumocócica 10v": {
        "doses_previstas": [2, 4, 12],
        "idade_min": 2,
        "idade_max": 59,
    },
    "Meningocócica C": {
        "doses_previstas": [3, 5, 12],
        "idade_min": 3,
        "idade_max": 59,
    },
    "Tríplice Viral (SCR)": {
        "doses_previstas": [12, 15],
        "idade_min": 12,
        "idade_max": 59,
    },
    "DTP": {
        "doses_previstas": [15, 48],
        "idade_min": 15,
        "idade_max": 72,
    },
    "Hepatite A": {
        "doses_previstas": [15],
        "idade_min": 15,
        "idade_max": 59,
    },
    "Febre Amarela": {
        "doses_previstas": [9, 48],
        "idade_min": 9,
        "idade_max": 59,
    },
}

# ==========================================================
# CONFIGURACOES GERAIS
# ==========================================================

CONFIGURACOES = {
    "ano_calendario": 2026,
    "modo_desenvolvimento": True,
    "permitir_intervalo_excepcional_automatico": False,
    "exigir_datas_doses_anteriores": True,
    "exigir_triagem_clinica": True,
    "fase_transicao_pneumococica": True,
    "permitir_recomendacao_assistencial": False,
}

STATUS_VACINAL = {
    "INDICADA": "Vacina indicada para hoje",
    "AGENDAR": "Vacina a agendar",
    "COMPLETO": "Esquema vacinal completo",
    "FORA_IDADE": "Fora da faixa etaria de rotina",
    "INTERVALO": "Aguardar intervalo recomendado",
    "AVALIAR": "Necessita avaliacao individual",
    "CONTRAINDICADA": "Contraindicacao identificada",
    "ADIAR": "Vacina temporariamente adiada",
    "HISTORICO_INCOMPLETO": "Historico insuficiente",
    "PERDA_OPORTUNIDADE": "Perda da oportunidade vacinal",
}

# ==========================================================
# NOVA BASE DE REGRAS VACINAIS
# ==========================================================

REGRAS_2026 = {

    # ------------------------------------------------------
    # 01 - BCG
    # ------------------------------------------------------

    "BCG": {
        "nome": "BCG",
        "esquema": "Dose unica",
        "total_doses": 1,
        "peso_minimo_gramas": 2000,
        "doses": [
            {
                "dose": "DU",
                "idade_recomendada_meses": 0,
                "idade_minima_meses": 0,
                "idade_maxima_exclusiva_meses": 60,
            }
        ],
        "observacoes": [
            "Preferencialmente ao nascer.",
            "Adiar se peso inferior a 2000 gramas.",
            "Ausencia de cicatriz isoladamente nao "
            "indica revacinacao.",
            "Avaliar imunodeficiencia e exposicao ao HIV.",
            "Contatos de hanseniase possuem regras proprias.",
        ],
        "paginas_normativa": [9, 10, 11, 12],
    },

    # ------------------------------------------------------
    # 02 - HEPATITE B
    # ------------------------------------------------------

    "Hepatite B": {
        "nome": "Hepatite B monovalente",
        "esquema": "Dose neonatal",
        "componentes": ["HB"],
        "doses": [
            {
                "dose": "DN",
                "idade_recomendada_meses": 0,
                "idade_minima_meses": 0,
                "limite_idade_texto": "Ate 1 mes de vida",
                "preferencialmente_horas": 12,
            }
        ],
        "observacoes": [
            "Administrar preferencialmente nas primeiras "
            "12 horas de vida.",
            "Apos o limite neonatal, avaliar esquema "
            "com pentavalente.",
            "Considerar doses anteriores contendo HB.",
            "Filhos de maes HBsAg positivas ou com "
            "situacao desconhecida exigem avaliacao propria.",
            "A partir dos 7 anos, avaliar esquema "
            "com hepatite B monovalente.",
        ],
        "paginas_normativa": [6, 7, 8, 9],
    },

    # ------------------------------------------------------
    # 03 - PENTAVALENTE
    # ------------------------------------------------------

    "Pentavalente": {
        "nome": "Pentavalente",
        "esquema": "Tres doses",
        "total_doses": 3,
        "componentes": [
            "Difteria",
            "Tetano",
            "Coqueluche",
            "HB",
            "Hib",
        ],
        "idade_maxima_exclusiva_meses": 84,
        "intervalo_recomendado_dias": 60,
        "intervalo_minimo_excepcional_dias": 30,
        "doses": [
            {
                "dose": "D1",
                "idade_recomendada_meses": 2,
                "idade_minima_excepcional_semanas": 6,
            },
            {
                "dose": "D2",
                "idade_recomendada_meses": 4,
                "dose_anterior": "D1",
            },
            {
                "dose": "D3",
                "idade_recomendada_meses": 6,
                "idade_minima_meses": 6,
                "dose_anterior": "D2",
                "intervalo_minimo_desde_D1_meses": 4,
            },
        ],
        "observacoes": [
            "Nao reiniciar esquema por atraso.",
            "D3 somente a partir dos 6 meses de idade.",
            "Garantir intervalo minimo de 4 meses "
            "entre D1 e D3.",
            "Contraindicada a partir dos 7 anos.",
            "Reforcos de rotina com DTP.",
        ],
        "paginas_normativa": [13, 14, 15],
    },

    # ------------------------------------------------------
    # 04 - POLIOMIELITE VIP
    # ------------------------------------------------------

    "VIP": {
        "nome": "Poliomielite inativada",
        "esquema": "Tres doses e dois reforcos",
        "total_doses": 5,
        "idade_maxima_exclusiva_meses": 60,
        "intervalo_recomendado_dias": 60,
        "intervalo_minimo_excepcional_dias": 30,
        "doses": [
            {
                "dose": "D1",
                "idade_recomendada_meses": 2,
            },
            {
                "dose": "D2",
                "idade_recomendada_meses": 4,
                "dose_anterior": "D1",
            },
            {
                "dose": "D3",
                "idade_recomendada_meses": 6,
                "dose_anterior": "D2",
            },
            {
                "dose": "R1",
                "idade_recomendada_meses": 15,
                "dose_anterior": "D3",
                "intervalo_minimo_meses": 6,
            },
            {
                "dose": "R2",
                "idade_recomendada_meses": 48,
                "dose_anterior": "R1",
                "intervalo_minimo_meses": 6,
            },
        ],
        "observacoes": [
            "Esquema basico de tres doses.",
            "Primeiro reforco aos 15 meses.",
            "Segundo reforco aos 4 anos.",
            "Atualizar esquema em atraso conforme "
            "historico e intervalos.",
            "Historico com VOP exige avaliacao propria.",
            "Viajantes internacionais possuem regras proprias.",
        ],
        "paginas_normativa": [15, 16],
    },

    # ------------------------------------------------------
    # 05 - ROTAVIRUS
    # ------------------------------------------------------

    "Rotavirus": {
        "nome": "Rotavirus humano",
        "esquema": "Duas doses",
        "total_doses": 2,
        "intervalo_recomendado_dias": 60,
        "intervalo_minimo_excepcional_dias": 30,
        "doses": [
            {
                "dose": "D1",
                "idade_recomendada_meses": 2,
                "idade_minima_meses": 1,
                "idade_minima_dias_adicionais": 15,
                "idade_maxima_meses": 11,
                "idade_maxima_dias_adicionais": 29,
            },
            {
                "dose": "D2",
                "idade_recomendada_meses": 4,
                "idade_minima_meses": 3,
                "idade_minima_dias_adicionais": 15,
                "idade_maxima_meses": 23,
                "idade_maxima_dias_adicionais": 29,
                "dose_anterior": "D1",
            },
        ],
        "observacoes": [
            "Sem D1 dentro do limite etario, "
            "nao indicar D2 isoladamente.",
            "Nao repetir dose em caso de vomito "
            "ou regurgitacao.",
            "Avaliar contraindicacoes e precaucoes.",
        ],
        "paginas_normativa": [16, 17, 18],
    },

    # ------------------------------------------------------
    # 06 - PNEUMOCOCICA
    # ESQUEMA DE TRANSICAO VPC10 / VPC20
    # ------------------------------------------------------

    "Pneumococica": {
        "nome": "Pneumococica conjugada",
        "regra_especial": True,
        "idade_maxima_exclusiva_meses": 60,
        "intervalo_recomendado_dias": 60,
        "intervalo_minimo_excepcional_dias": 30,
        "intervalo_reforco_dias": 60,
        "doses": [
            {
                "dose": "D1",
                "idade_recomendada_meses": 2,
                "produto": "VPC20",
            },
            {
                "dose": "D2",
                "idade_recomendada_meses": 4,
                "produto": "VPC10",
                "produto_alternativo": "VPC20",
            },
            {
                "dose": "R1",
                "idade_recomendada_meses": 12,
                "produto": "VPC20",
            },
        ],
        "observacoes": [
            "Esquema referente a fase de transicao.",
            "Na indisponibilidade de VPC10, iniciar "
            "ou completar esquema com VPC20.",
            "Avaliacao depende da idade e do produto "
            "utilizado nas doses anteriores.",
            "Nao indicar doses adicionais automaticamente "
            "para esquema completo com VPC10.",
            "Condicoes clinicas especiais exigem "
            "avaliacao conforme CRIE.",
        ],
        "paginas_normativa": [18, 19, 20, 21, 22, 23],
    },

    # ------------------------------------------------------
    # 07 - MENINGOCOCICA C
    # ------------------------------------------------------

    "Meningococica C": {
        "nome": "Meningococica C conjugada",
        "esquema": "Duas doses basicas",
        "total_doses": 2,
        "idade_maxima_exclusiva_meses": 12,
        "intervalo_recomendado_dias": 60,
        "intervalo_minimo_excepcional_dias": 30,
        "regra_especial": True,
        "doses": [
            {
                "dose": "D1",
                "idade_recomendada_meses": 3,
            },
            {
                "dose": "D2",
                "idade_recomendada_meses": 5,
                "dose_anterior": "D1",
            },
        ],
        "observacoes": [
            "Reforco aos 12 meses com Men ACWY.",
            "Crianca de 11 meses sem historico: "
            "avaliar esquema de uma dose basica "
            "seguida de reforco com Men ACWY.",
            "A partir dos 12 meses, avaliar Men ACWY.",
        ],
        "paginas_normativa": [23, 24, 25],
    },

    # ------------------------------------------------------
    # 08 - MENINGOCOCICA ACWY
    # ------------------------------------------------------

    "Meningococica ACWY": {
        "nome": "Meningococica ACWY conjugada",
        "regra_especial": True,
        "doses": [
            {
                "dose": "R1",
                "idade_recomendada_meses": 12,
                "idade_minima_meses": 12,
                "idade_maxima_exclusiva_meses": 60,
            },
        ],
        "observacoes": [
            "Reforco de rotina aos 12 meses.",
            "Avaliar historico de Men C e Men ACWY.",
            "Considerar vacinada a crianca com dose "
            "de Men C recebida entre 12 meses e "
            "4 anos, 11 meses e 29 dias.",
            "Em esquemas iniciados em atraso antes "
            "dos 12 meses, avaliar intervalo de 60 dias.",
            "Esquema do adolescente sera tratado "
            "em modulo proprio.",
        ],
        "paginas_normativa": [36, 37],
    },

    # ------------------------------------------------------
    # 09 - INFLUENZA
    # ------------------------------------------------------

    "Influenza": {
        "nome": "Influenza trivalente",
        "idade_minima_meses": 6,
        "idade_maxima_exclusiva_meses": 72,
        "regra_especial": True,
        "periodicidade": "Anual por temporada",
        "primovacinacao": {
            "total_doses": 2,
            "intervalo_dias": 30,
        },
        "anos_subsequentes": {
            "total_doses": 1,
        },
        "observacoes": [
            "Avaliar historico de temporadas anteriores.",
            "Na primovacinacao, administrar duas doses "
            "com intervalo de 30 dias.",
            "Com pelo menos uma dose em anos anteriores, "
            "recomenda-se dose unica na temporada.",
            "Grupos especiais possuem indicacoes proprias.",
        ],
        "paginas_normativa": [25, 26, 27],
    },

    # ------------------------------------------------------
    # 10 - COVID-19
    # ------------------------------------------------------

    "COVID-19": {
        "nome": "Vacina COVID-19",
        "idade_minima_meses": 6,
        "idade_maxima_exclusiva_meses": 60,
        "regra_especial": True,
        "esquemas": {
            "Comirnaty": {
                "fabricante": "Pfizer",
                "total_doses": 3,
                "agenda_meses": [6, 7, 9],
                "intervalos_semanas": [4, 8],
            },
            "Spikevax": {
                "fabricante": "Moderna",
                "total_doses": 2,
                "agenda_meses": [6, 7],
                "intervalos_semanas": [4],
            },
        },
        "observacoes": [
            "Identificar fabricante e apresentacao.",
            "Avaliar historico vacinal completo.",
            "Criancas imunocomprometidas exigem "
            "avaliacao de esquema proprio.",
            "Doses periodicas dependem do grupo prioritario.",
            "Nao recomendar automaticamente reforco "
            "para todas as criancas saudaveis.",
            "Esquemas mistos exigem avaliacao especifica.",
        ],
        "paginas_normativa": [27, 28, 29],
    },

    # ------------------------------------------------------
    # 11 - FEBRE AMARELA
    # ------------------------------------------------------

    "Febre Amarela": {
        "nome": "Febre amarela atenuada",
        "regra_especial": True,
        "idade_minima_rotina_meses": 9,
        "intervalo_minimo_dias": 30,
        "doses": [
            {
                "dose": "D1",
                "idade_recomendada_meses": 9,
            },
            {
                "dose": "R1",
                "idade_recomendada_meses": 48,
                "dose_anterior": "D1",
            },
        ],
        "observacoes": [
            "Dose de rotina aos 9 meses.",
            "Reforco aos 4 anos.",
            "Duas doses validas antes dos 5 anos "
            "constituem esquema completo.",
            "A partir dos 5 anos, com uma dose recebida "
            "antes dos 5 anos, avaliar reforco.",
            "Uma dose padrao recebida a partir dos "
            "5 anos pode completar o esquema de rotina.",
            "Dose fracionada exige regra especifica.",
            "Vacinacao entre 6 e 8 meses somente "
            "em situacoes excepcionais.",
            "Avaliar simultaneidade com vacinas virais vivas.",
        ],
        "paginas_normativa": [30, 31, 32, 33, 34, 35],
    },

    # ------------------------------------------------------
    # 12 - TRIPLICE VIRAL
    # ------------------------------------------------------

    "Triplice Viral": {
        "nome": "Sarampo, caxumba e rubeola",
        "sigla": "SCR",
        "total_doses": 2,
        "idade_minima_rotina_meses": 12,
        "intervalo_recomendado_dias": 30,
        "intervalo_minimo_excepcional_dias": 15,
        "doses": [
            {
                "dose": "D1",
                "idade_recomendada_meses": 12,
            },
            {
                "dose": "D2",
                "idade_recomendada_meses": 15,
                "dose_anterior": "D1",
            },
        ],
        "observacoes": [
            "Doses recebidas antes dos 12 meses "
            "como dose zero nao contam para rotina.",
            "Reconhecer componentes da tetraviral.",
            "D2 preferencialmente junto com varicela D1.",
            "Avaliar imunossupressao e outras contraindicacoes.",
            "Avaliar intervalos com outras vacinas vivas.",
        ],
        "paginas_normativa": [37, 38, 39, 40],
    },

    # ------------------------------------------------------
    # 13 - DTP
    # ------------------------------------------------------

    "DTP": {
        "nome": "Triplice bacteriana",
        "esquema": "Dois reforcos",
        "total_doses": 2,
        "idade_maxima_exclusiva_meses": 84,
        "pre_requisito": {
            "vacina": "Pentavalente",
            "total_doses": 3,
        },
        "doses": [
            {
                "dose": "R1",
                "idade_recomendada_meses": 15,
                "intervalo_minimo_meses": 6,
                "dose_anterior": "Pentavalente D3",
            },
            {
                "dose": "R2",
                "idade_recomendada_meses": 48,
                "intervalo_minimo_meses": 6,
                "dose_anterior": "R1",
            },
        ],
        "observacoes": [
            "Avaliar esquema basico antes do reforco.",
            "Contraindicada a partir dos 7 anos.",
            "Criancas de 6 anos sem reforcos exigem "
            "avaliacao da janela etaria restante.",
            "Se nao houver tempo para R2 antes dos "
            "7 anos, avaliar seguimento com dT.",
        ],
        "paginas_normativa": [40, 41, 42],
    },

    # ------------------------------------------------------
    # 14 - VARICELA
    # ------------------------------------------------------

    "Varicela": {
        "nome": "Varicela monovalente",
        "total_doses": 2,
        "idade_minima_rotina_meses": 15,
        "idade_maxima_exclusiva_meses": 84,
        "intervalo_recomendado_meses": 3,
        "doses": [
            {
                "dose": "D1",
                "idade_recomendada_meses": 15,
            },
            {
                "dose": "D2",
                "idade_recomendada_meses": 48,
                "dose_anterior": "D1",
            },
        ],
        "observacoes": [
            "Avaliar historico pregresso da doenca.",
            "Reconhecer doses validas de tetraviral.",
            "Tetraviral pode ser utilizada na "
            "indisponibilidade da varicela monovalente, "
            "conforme indicacao.",
            "Surtos e grupos especiais possuem regras proprias.",
            "Avaliar intervalos com outras vacinas vivas.",
        ],
        "paginas_normativa": [42, 43, 44, 45, 46],
    },

    # ------------------------------------------------------
    # 15 - HEPATITE A
    # ------------------------------------------------------

    "Hepatite A": {
        "nome": "Hepatite A inativada",
        "total_doses": 1,
        "idade_maxima_exclusiva_meses": 60,
        "doses": [
            {
                "dose": "DU",
                "idade_recomendada_meses": 15,
                "idade_minima_rotina_meses": 15,
            },
        ],
        "observacoes": [
            "Dose unica aos 15 meses.",
            "Atualizacao de rotina antes dos 5 anos.",
            "Condicoes especiais exigem avaliacao "
            "conforme CRIE.",
        ],
        "paginas_normativa": [46],
    },
}

# ==========================================================
# COMPONENTES DOS IMUNOBIOLOGICOS
# ==========================================================

COMPONENTES_VACINAIS = {
    "BCG": ["BCG"],
    "Hepatite B": ["HB"],
    "Pentavalente": [
        "Difteria", "Tetano", "Coqueluche", "HB", "Hib"
    ],
    "VIP": ["Poliomielite"],
    "VOP": ["Poliomielite"],
    "Rotavirus": ["Rotavirus"],
    "VPC10": ["Pneumococo"],
    "VPC20": ["Pneumococo"],
    "Meningococica C": ["Meningococo C"],
    "Meningococica ACWY": [
        "Meningococo A",
        "Meningococo C",
        "Meningococo W",
        "Meningococo Y",
    ],
    "Triplice Viral": ["Sarampo", "Caxumba", "Rubeola"],
    "Tetraviral": [
        "Sarampo", "Caxumba", "Rubeola", "Varicela"
    ],
    "Varicela": ["Varicela"],
    "DTP": ["Difteria", "Tetano", "Coqueluche"],
    "dT": ["Difteria", "Tetano"],
    "Hepatite A": ["HA"],
    "Febre Amarela": ["Febre Amarela"],
    "Influenza": ["Influenza"],
    "COVID-19": ["SARS-CoV-2"],
}

# ==========================================================
# VACINAS QUE EXIGEM AVALIACAO DE SIMULTANEIDADE
# ==========================================================

VACINAS_VIRAIS_VIVAS = [
    "Triplice Viral",
    "Tetraviral",
    "Varicela",
    "Febre Amarela",
]

# ==========================================================
# REGRAS PENDENTES DE IMPLEMENTACAO NO MOTOR
# ==========================================================

REGRAS_PENDENTES = [
    "Validacao cronologica das doses anteriores",
    "Calculo de idade em anos, meses e dias",
    "Calculo de intervalos em meses de calendario",
    "Esquemas vacinais em atraso",
    "Transicao VPC10 e VPC20",
    "Historico de vacinas combinadas",
    "Historico VIP e VOP",
    "Simultaneidade entre vacinas",
    "Contraindicacoes e precaucoes",
    "Condicoes clinicas especiais",
    "Esquemas de COVID-19 por fabricante",
    "Influenza por temporada",
    "Vacinacao de adolescentes",
    "Validacao tecnica e assistencial",
]

# ==========================================================
# FUNCOES DE CONSULTA
# ==========================================================

def obter_regra(nome_vacina):
    return REGRAS_2026.get(nome_vacina)


def listar_vacinas():
    return list(REGRAS_2026.keys())


def obter_componentes(nome_vacina):
    return COMPONENTES_VACINAIS.get(nome_vacina, [])


def obter_versao():
    return {
        "sistema": VERSAO_SISTEMA,
        "normativa": VERSAO_NORMATIVA,
        "validado": VALIDADO_PARA_USO_ASSISTENCIAL,
    }


def verificar_liberacao_assistencial():
    if not VALIDADO_PARA_USO_ASSISTENCIAL:
        raise RuntimeError(
            "Sistema em desenvolvimento. "
            "Nao liberado para uso assistencial."
        )

    return True
