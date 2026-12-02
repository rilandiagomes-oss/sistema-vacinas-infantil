# regras_vacinas.py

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

# =====================================================
# IMUNIZA CAMACARI
# BASE DE REGRAS VACINAIS - 2026
# VERSAO EM DESENVOLVIMENTO
# =====================================================

VERSAO_NORMATIVA = "2026"
VALIDADO_PARA_USO_ASSISTENCIAL = False

FONTE_NORMATIVA = (
    "Instrucao Normativa do Calendario "
    "Nacional de Vacinacao - 2026"
)

REGRAS_2026 = {

    # =================================================
    # BCG
    # =================================================

    "BCG": {
        "nome": "BCG",
        "esquema": "Dose unica",
        "total_doses": 1,

        "doses": [
            {
                "dose": "DU",
                "idade_recomendada_meses": 0,
                "idade_minima_meses": 0,
                "idade_maxima_meses": 59,
                "idade_maxima_dias_adicionais": 29,
            }
        ],

        "peso_minimo_gramas": 2000,

        "observacoes": [
            "Preferencialmente ao nascer.",
            "Adiar se peso inferior a 2000 gramas.",
            "Ausencia de cicatriz isoladamente nao "
            "indica revacinacao.",
            "Contatos de hanseniase exigem regra propria.",
            "Avaliar imunodeficiencia e exposicao ao HIV.",
        ],

        "paginas_normativa": [9, 10, 11, 12],
    },

    # =================================================
    # HEPATITE B - DOSE AO NASCER
    # =================================================

    "Hepatite B": {
        "nome": "Hepatite B monovalente",
        "esquema": "Dose neonatal",

        "doses": [
            {
                "dose": "DN",
                "idade_recomendada_meses": 0,
                "idade_minima_meses": 0,
                "limite_idade_texto": "Ate 1 mes de vida",
                "preferencialmente_horas": 12,
            }
        ],

        "componentes": ["HB"],

        "observacoes": [
            "Administrar preferencialmente nas "
            "primeiras 12 horas de vida.",
            "Apos o limite neonatal, avaliar esquema "
            "com pentavalente.",
            "Filhos de maes HBsAg positivas ou com "
            "situacao desconhecida exigem avaliacao propria.",
            "Considerar doses anteriores contendo HB.",
        ],

        "paginas_normativa": [6, 7, 8, 9],
    },

    # =================================================
    # PENTAVALENTE
    # =================================================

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

        "idade_maxima_meses": 83,
        "idade_maxima_dias_adicionais": 29,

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
            }
        ],

        "observacoes": [
            "Nao reiniciar esquema por atraso.",
            "A terceira dose nao pode ser administrada "
            "antes dos 6 meses de idade.",
            "Garantir intervalo minimo de 4 meses "
            "entre D1 e D3.",
            "Contraindicada a partir dos 7 anos.",
            "Reforcos de rotina com DTP.",
        ],

        "paginas_normativa": [13, 14, 15],
    },

    # =================================================
    # ROTAVIRUS
    # =================================================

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
            }
        ],

        "observacoes": [
            "Sem D1 dentro da idade permitida, "
            "nao indicar D2 isoladamente.",
            "Nao repetir a dose em caso de vomito "
            "ou regurgitacao.",
            "Avaliar contraindicacoes e precaucoes "
            "antes da administracao.",
        ],

        "paginas_normativa": [16, 17, 18],
    },

    # =================================================
    # MENINGOCOCICA ACWY
    # =================================================

    "Meningococica ACWY": {
        "nome": "Meningococica ACWY",
        "esquema": "Reforco infantil",

        "doses": [
            {
                "dose": "R1",
                "idade_recomendada_meses": 12,
                "idade_minima_meses": 12,
                "idade_maxima_meses": 59,
                "idade_maxima_dias_adicionais": 29,
            }
        ],

        "observacoes": [
            "Reforco de rotina aos 12 meses.",
            "Entre 12 meses e 4 anos, 11 meses e 29 dias, "
            "avaliar historico de Men C e Men ACWY.",
            "Considerar vacinada a crianca com dose "
            "de Men C recebida nessa faixa etaria.",
            "Esquema do adolescente sera tratado "
            "em modulo proprio.",
        ],

        "paginas_normativa": [36, 37],
    },
}
