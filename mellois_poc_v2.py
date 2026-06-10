#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
╔══════════════════════════════════════════════════════════════════════════════════╗
║  🌿 REKARBON × MELLOIS EN POITOU — POC FILIÈRE BIOCHAR CERTIFIÉE MRV           ║
╠══════════════════════════════════════════════════════════════════════════════════╣
║  Communauté de Communes Mellois en Poitou · Deux-Sèvres (79) · FR              ║
║  48 000 hab · 62 communes · 1 292 km² · Nouvelle-Aquitaine                     ║
║  Flux : Déchets verts + Lisiers + F&L + Bois/Bocage                            ║
║  Standards : VM0044 · AMS-III · ISO 14064 · EBC · Puro.earth                  ║
║  © 2026 REKARBON / OLYA SAS · SIREN 945 090 413 · www.rekarbon.com            ║
╚══════════════════════════════════════════════════════════════════════════════════╝
"""

import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
import hashlib
import time
from datetime import datetime, timedelta
import numpy as np

# ─────────────────────────────────────────────────────────────────
# CONFIG
# ─────────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="REKARBON × Mellois en Poitou",
    page_icon="🌿",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ─────────────────────────────────────────────────────────────────
# CSS PREMIUM — Style REKARBON validé
# ─────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@300;400;500;600;700&family=Inter:wght@300;400;500;600;700;800&display=swap');

:root {
    --teal: #00D4AA;
    --teal-dark: #00A880;
    --teal-dim: #00D4AA22;
    --bg: #0A0E1A;
    --bg2: #0D1520;
    --bg3: #111B2E;
    --border: #1A2840;
    --border2: #243350;
    --text: #E8EDF5;
    --text2: #8899AA;
    --text3: #556677;
}

* { font-family: 'Inter', sans-serif; }
code, .mono { font-family: 'JetBrains Mono', monospace !important; }

#MainMenu, footer, .stDeployButton { visibility: hidden; display: none; }

/* SUPPRIME BANDE BLANCHE EN HAUT */
div[data-testid="stHeader"] { display:none !important; height:0 !important; }
div[data-testid="stToolbar"] { display:none !important; }
div[data-testid="stDecoration"] { display:none !important; }
div[data-testid="stStatusWidget"] { display:none !important; }
div[data-testid="stAppViewContainer"] { margin-top:0 !important; padding-top:0 !important; }
div[data-testid="stAppViewContainer"] > section > div:first-child { padding-top:0 !important; }
div[data-testid="stAppViewContainer"] > section { padding-top:0 !important; margin-top:0 !important; }
.stApp > header { display:none !important; }
.css-18e3th9 { padding-top:0 !important; }
.css-1d391kg { padding-top:0 !important; }
.main .block-container { padding-top:0 !important; margin-top:0 !important; }
section.main > div { padding-top:0 !important; }

.stApp { background: var(--bg) !important; color: var(--text) !important; }
.main .block-container { padding: 0 2rem 2rem 2rem; max-width: 1400px; }

/* SIDEBAR */
section[data-testid="stSidebar"] {
    background: #080C14 !important;
    border-right: 1px solid var(--border);
}
section[data-testid="stSidebar"] * { color: var(--text2) !important; }
section[data-testid="stSidebar"] .stRadio label { 
    color: var(--text) !important; 
    font-size: 0.88rem;
    padding: 6px 0;
}

/* HEADER */
.rk-header {
    background: linear-gradient(135deg, #080C14 0%, #0D1A2A 50%, #080C14 100%);
    border: 1px solid var(--border2);
    border-top: 2px solid var(--teal);
    border-radius: 0 0 16px 16px;
    padding: 20px 32px;
    margin: -1rem -2rem 28px -2rem;
    display: flex;
    align-items: center;
    justify-content: space-between;
}
.rk-logo-wrap { display: flex; align-items: center; gap: 16px; }
.rk-hex {
    width: 46px; height: 46px;
    background: linear-gradient(135deg, var(--teal), #00A880);
    clip-path: polygon(50% 0%,100% 25%,100% 75%,50% 100%,0% 75%,0% 25%);
    display: flex; align-items: center; justify-content: center;
    font-family: 'JetBrains Mono', monospace;
    font-weight: 700; font-size: 14px; color: #0A0E1A;
}
.rk-brand {
    font-family: 'JetBrains Mono', monospace;
    font-weight: 700; font-size: 20px; letter-spacing: 4px;
    background: linear-gradient(90deg, var(--teal), #00A880);
    -webkit-background-clip: text; -webkit-text-fill-color: transparent;
}
.rk-sub { font-size: 0.75rem; color: var(--text3); letter-spacing: 0.05em; margin-top: 2px; }
.rk-badge {
    background: var(--teal-dim);
    border: 1px solid var(--teal);
    border-radius: 20px;
    padding: 4px 14px;
    font-size: 0.72rem;
    color: var(--teal);
    font-family: 'JetBrains Mono', monospace;
    letter-spacing: 0.08em;
}

/* PAGE TITLE */
.page-title {
    font-size: 1.5rem; font-weight: 700;
    color: var(--text);
    border-left: 3px solid var(--teal);
    padding-left: 16px;
    margin: 0 0 24px 0;
}
.page-sub { font-size: 0.85rem; color: var(--text2); margin-top: 4px; }

/* KPI CARDS */
.kpi-card {
    background: var(--bg2);
    border: 1px solid var(--border);
    border-radius: 12px;
    padding: 20px 18px;
    text-align: center;
    transition: all 0.2s;
    height: 100%;
}
.kpi-card:hover { border-color: var(--teal); transform: translateY(-1px); }
.kpi-val { font-size: 2.2rem; font-weight: 800; color: var(--teal); line-height: 1.1; }
.kpi-val-sm { font-size: 1.6rem; font-weight: 700; color: var(--teal); }
.kpi-lbl { font-size: 0.72rem; color: var(--text2); margin-top: 6px; text-transform: uppercase; letter-spacing: 0.1em; }
.kpi-sub2 { font-size: 0.78rem; color: var(--text3); margin-top: 3px; }

/* SECTION */
.sec-title {
    font-size: 0.85rem; font-weight: 600;
    color: var(--text2);
    text-transform: uppercase;
    letter-spacing: 0.12em;
    margin: 28px 0 14px 0;
    padding-bottom: 8px;
    border-bottom: 1px solid var(--border);
}

/* FLUX CARDS */
.flux-card {
    background: var(--bg2);
    border: 1px solid var(--border);
    border-left: 3px solid var(--teal);
    border-radius: 10px;
    padding: 16px 20px;
    margin-bottom: 10px;
    transition: border-color 0.2s;
}
.flux-card:hover { border-color: var(--teal); }
.flux-title { font-weight: 600; color: var(--text); font-size: 0.92rem; }
.flux-row { display: flex; justify-content: space-between; align-items: center; margin-top: 8px; }
.flux-val { font-family: 'JetBrains Mono', monospace; color: var(--teal); font-weight: 600; font-size: 0.9rem; }
.flux-src { color: var(--text3); font-size: 0.73rem; margin-top: 4px; }

/* CERT BLOCK */
.cert-block {
    background: #050A0F;
    border: 1px solid var(--teal);
    border-radius: 10px;
    padding: 20px 24px;
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.73rem;
    color: var(--teal);
    line-height: 1.8;
    word-break: break-all;
}
.cert-line-dim { color: var(--text3); }
.cert-line-white { color: var(--text); }

/* ALERT */
.alert-reg {
    background: #0A1A10;
    border: 1px solid var(--teal);
    border-radius: 8px;
    padding: 12px 16px;
    color: var(--teal);
    font-size: 0.82rem;
    margin: 12px 0;
}
.alert-warn {
    background: #1A1000;
    border: 1px solid #FFB800;
    border-radius: 8px;
    padding: 12px 16px;
    color: #FFB800;
    font-size: 0.82rem;
    margin: 12px 0;
}

/* TABLE */
.data-row {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 9px 0;
    border-bottom: 1px solid var(--border);
    font-size: 0.85rem;
}
.data-row:last-child { border-bottom: none; }
.data-key { color: var(--text2); }
.data-val { color: var(--text); font-weight: 600; text-align: right; }
.data-val-teal { color: var(--teal); font-weight: 700; font-family: 'JetBrains Mono', monospace; }

/* PARTNER CARD */
.partner-card {
    background: var(--bg2);
    border: 1px solid var(--border);
    border-radius: 10px;
    padding: 18px 20px;
    height: 100%;
}
.partner-title { 
    font-weight: 700; color: var(--teal); 
    font-size: 0.9rem; margin-bottom: 12px;
    border-bottom: 1px solid var(--border); padding-bottom: 8px;
}
.partner-item { 
    font-size: 0.82rem; color: var(--text2); 
    padding: 4px 0; display: flex; align-items: flex-start; gap: 8px;
}
.partner-item::before { content: "▸"; color: var(--teal); flex-shrink: 0; }

/* ARCH NODE */
.arch-node {
    background: var(--bg3);
    border: 1px solid var(--border2);
    border-left: 3px solid var(--teal);
    border-radius: 8px;
    padding: 12px 16px;
    margin-bottom: 6px;
    display: flex;
    align-items: center;
    gap: 14px;
}
.arch-level { 
    font-family: 'JetBrains Mono', monospace;
    color: var(--teal); font-size: 0.7rem; font-weight: 700;
    min-width: 60px;
}
.arch-name { font-weight: 600; color: var(--text); font-size: 0.87rem; }
.arch-desc { font-size: 0.75rem; color: var(--text2); margin-top: 2px; }

/* PROGRESS BAR */
.progress-wrap { margin: 6px 0; }
.progress-label { display: flex; justify-content: space-between; font-size: 0.78rem; color: var(--text2); margin-bottom: 3px; }
.progress-bar-bg { background: var(--border); border-radius: 4px; height: 6px; }
.progress-bar-fill { background: linear-gradient(90deg, var(--teal-dark), var(--teal)); border-radius: 4px; height: 6px; transition: width 0.8s; }

div[data-testid="stMetric"] { background: var(--bg2); border-radius: 10px; padding: 12px 16px; border: 1px solid var(--border); }
div[data-testid="stMetric"] label { color: var(--text2) !important; font-size: 0.78rem !important; }
div[data-testid="stMetric"] [data-testid="stMetricValue"] { color: var(--teal) !important; }
</style>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────────────────────────
# DATA TERRITOIRE (sources vérifiées)
# ─────────────────────────────────────────────────────────────────
MELLOIS = {
    "territoire": {
        "nom": "Communauté de Communes Mellois en Poitou",
        "dept": "Deux-Sèvres (79)",
        "region": "Nouvelle-Aquitaine",
        "pop": 48000,
        "communes": 62,
        "superficie_km2": 1292,
        "densite": 37.8,
        "siège": "Melle (79500)",
    },
    "dechets_verts": {
        "tonnage_min": 7500,
        "tonnage_max": 9000,
        "tonnage_central": 8200,
        "plateformes": ["Lezay (~3 000 t/an)", "Mougon/Aigondigné (~3 000 t/an)"],
        "kg_hab": 125,
        "objectif_reduction_pct": 15,
        "source": "SINOE/ADEME · PLPDMA Mellois",
        "cout_traitement_eur_t": 80,
    },
    "cheptel": {
        "bovins": 40000,
        "porcins": 17500,
        "volailles": 350000,
        "lisiers_brut_t": 450000,
        "source": "Agreste RGA · Chambre Agriculture 79",
        "cooperatives": ["Océalia", "Terrena", "InVivo"],
    },
    "foret_bocage": {
        "ha_foret": 12000,
        "pct_territoire": 13,
        "km_haies": 3850,
        "essences": "Feuillus (chênes, châtaigniers)",
        "reamanents_ms_t": 13500,
        "gestionnaires": ["CRPF Nouvelle-Aquitaine", "ONF", "Propriétaires privés (85%)"],
        "source": "IGN IFN · PAC BCAE 8 · CRPF",
    },
    "fl": {
        "tonnage_t": 3000,
        "source": "IAA locales · GMS · Marchés · Coopératives",
        "acteurs": ["Grande distribution", "Marchés Melle/Chef-Boutonne", "IAA agroalimentaire"],
    },
    "financement": {
        "leader": "GAL LEADER Nouvelle-Aquitaine",
        "bpi": "BPI Prototypes Agricoles",
        "france2030": "France 2030",
        "ademe": "ADEME / Décarb'Flash",
    }
}

# ─────────────────────────────────────────────────────────────────
# CONSTANTES MRV
# ─────────────────────────────────────────────────────────────────
MRV = {
    "humidite_dv": 0.50,
    "humidite_lisier": 0.92,
    "humidite_fl": 0.75,
    "rendement_pyrolyse": 0.35,
    "co2_per_t_biochar": 2.8,
    "co2_evitement_lisier": 0.18,
    "prix_biochar_eur": 650,
    "prix_vm0044": 85,
    "prix_amsiii": 18,
    "prix_vm0042": 25,
}

# ─────────────────────────────────────────────────────────────────
# FONCTIONS
# ─────────────────────────────────────────────────────────────────
def simulate(dv_t, lisier_pct, fl_t, bois_pct,
             prix_biochar=None, prix_vm0044=None, prix_amsiii=None):
    pb = prix_biochar or MRV["prix_biochar_eur"]
    pv = prix_vm0044 or MRV["prix_vm0044"]
    pa = prix_amsiii or MRV["prix_amsiii"]

    ms_dv = dv_t * (1 - MRV["humidite_dv"])
    bc_dv = ms_dv * MRV["rendement_pyrolyse"]

    lisier_t = MELLOIS["cheptel"]["lisiers_brut_t"] * (lisier_pct / 100)
    ms_lisier = lisier_t * (1 - MRV["humidite_lisier"])
    bc_lisier = ms_lisier * MRV["rendement_pyrolyse"]
    cr_ams = lisier_t * MRV["co2_evitement_lisier"]

    ms_fl = fl_t * (1 - MRV["humidite_fl"])
    bc_fl = ms_fl * MRV["rendement_pyrolyse"]

    bois_ms = MELLOIS["foret_bocage"]["reamanents_ms_t"] * (bois_pct / 100)
    bc_bois = bois_ms * MRV["rendement_pyrolyse"]

    bc_total = bc_dv + bc_lisier + bc_fl + bc_bois
    co2_vm0044 = bc_total * MRV["co2_per_t_biochar"]
    co2_total = co2_vm0044 + cr_ams

    rev_bc = bc_total * pb
    rev_vm = co2_vm0044 * pv
    rev_ams = cr_ams * pa
    rev_total = rev_bc + rev_vm + rev_ams

    eco_dv = dv_t * MELLOIS["dechets_verts"]["cout_traitement_eur_t"]

    return {
        "dv_t": dv_t, "ms_dv": ms_dv, "bc_dv": bc_dv,
        "lisier_t": lisier_t, "ms_lisier": ms_lisier, "bc_lisier": bc_lisier,
        "fl_t": fl_t, "ms_fl": ms_fl, "bc_fl": bc_fl,
        "bois_ms": bois_ms, "bc_bois": bc_bois,
        "bc_total": bc_total,
        "co2_vm0044": co2_vm0044, "cr_ams": cr_ams, "co2_total": co2_total,
        "rev_bc": rev_bc, "rev_vm": rev_vm, "rev_ams": rev_ams, "rev_total": rev_total,
        "eco_dv": eco_dv,
        "part_coll": rev_total * 0.15,
    }

def cert_hash(R):
    s = f"MELL-{R['bc_total']:.2f}-{R['co2_total']:.2f}-{datetime.now().isoformat()[:19]}"
    return hashlib.sha256(s.encode()).hexdigest()

def fig_layout(fig, h=320):
    fig.update_layout(
        height=h,
        paper_bgcolor="#0D1520", plot_bgcolor="#0D1520",
        font=dict(color="#E8EDF5", family="Inter", size=11),
        margin=dict(t=24, b=16, l=0, r=8),
        legend=dict(bgcolor="#0D1520", bordercolor="#1A2840", font=dict(size=10)),
        xaxis=dict(gridcolor="#1A2840", linecolor="#1A2840"),
        yaxis=dict(gridcolor="#1A2840", linecolor="#1A2840"),
    )
    return fig

def progress_bar(label, val, max_val, suffix="t"):
    pct = min(100, val / max_val * 100)
    return f"""
    <div class="progress-wrap">
        <div class="progress-label"><span>{label}</span><span>{val:,.0f} {suffix} ({pct:.0f}%)</span></div>
        <div class="progress-bar-bg"><div class="progress-bar-fill" style="width:{pct}%"></div></div>
    </div>"""

# ─────────────────────────────────────────────────────────────────
# SIDEBAR
# ─────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("""
    <div style="text-align:center; padding: 16px 0 8px 0;">
        <div style="font-family:'JetBrains Mono',monospace; font-weight:700; font-size:18px;
            letter-spacing:4px; background:linear-gradient(90deg,#00D4AA,#00A880);
            -webkit-background-clip:text; -webkit-text-fill-color:transparent;">
            REKARBON
        </div>
        <div style="font-size:0.7rem; color:#556677; margin-top:2px;">MRV Infrastructure · v2.0</div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("---")
    page = st.radio("Navigation", [
        "🏠  Accueil",
        "📊  Gisements territoire",
        "⚗️  Simulation filière",
        "💰  Business case",
        "📈  Projection 5 ans",
        "🤝  Modèle partenarial",
        "🔐  Architecture MRV",
        "📜  Certification",
    ], label_visibility="collapsed")

    st.markdown("---")
    st.markdown("<div style='font-size:0.75rem; color:#556677; font-weight:600; text-transform:uppercase; letter-spacing:0.1em;'>Paramètres simulation</div>", unsafe_allow_html=True)

    dv_t = st.slider("🍃 Déchets verts (t/an)", 5000, 12000, 8200, 100)
    lisier_pct = st.slider("🐄 Lisiers mobilisés (%)", 1, 20, 5, 1)
    fl_t = st.slider("🥦 Déchets F&L (t/an)", 500, 6000, 2500, 100)
    bois_pct = st.slider("🌲 Rémanents bois (%)", 10, 100, 40, 5)

    st.markdown("---")
    st.markdown("<div style='font-size:0.75rem; color:#556677; font-weight:600; text-transform:uppercase; letter-spacing:0.1em;'>Prix marché</div>", unsafe_allow_html=True)
    p_bc = st.number_input("Biochar (€/t)", 300, 1500, 650, 50)
    p_vm = st.number_input("VM0044 (€/tCO₂)", 20, 200, 85, 5)
    p_am = st.number_input("AMS-III (€/tCO₂)", 5, 50, 18, 1)

    st.markdown("---")
    st.caption("📍 Mellois en Poitou · Deux-Sèvres (79)")
    st.caption("📡 Ed25519 · SHA-256 · ISO 14064")
    st.caption("© OLYA SAS 2026 · SIREN 945 090 413")

# ─────────────────────────────────────────────────────────────────
# CALCUL
# ─────────────────────────────────────────────────────────────────
R = simulate(dv_t, lisier_pct, fl_t, bois_pct, p_bc, p_vm, p_am)
H = cert_hash(R)
NOW = datetime.now()

# ─────────────────────────────────────────────────────────────────
# HEADER COMMUN
# ─────────────────────────────────────────────────────────────────
st.markdown(f"""
<div class="rk-header">
    <div class="rk-logo-wrap">
        <div class="rk-hex">RK</div>
        <div>
            <div class="rk-brand">REKARBON</div>
            <div class="rk-sub">MRV Infrastructure · Mellois en Poitou × Biochar</div>
        </div>
    </div>
    <div style="display:flex; gap:10px; flex-wrap:wrap; justify-content:flex-end;">
        <div class="rk-badge">VM0044 · AMS-III</div>
        <div class="rk-badge">ISO 14064</div>
        <div class="rk-badge">Ed25519</div>
        <div class="rk-badge">Puro.earth EBC</div>
    </div>
</div>
""", unsafe_allow_html=True)

# ═══════════════════════════════════════════════════════════════
# PAGE : ACCUEIL
# ═══════════════════════════════════════════════════════════════
if page == "🏠  Accueil":
    st.markdown('<div class="page-title">Filière Biochar Certifiée MRV<br><span class="page-sub">Mellois en Poitou · Deux-Sèvres · Nouvelle-Aquitaine</span></div>', unsafe_allow_html=True)

    c1, c2, c3, c4, c5 = st.columns(5)
    cards = [
        (f"{R['bc_total']:,.0f} t", "Biochar / an", "4 flux combinés"),
        (f"{R['co2_total']:,.0f}", "tCO₂eq certifiées", "VM0044 + AMS-III"),
        (f"{R['rev_total']/1e6:.2f} M€", "Revenus annuels", "Biochar + crédits"),
        (f"{min(100,R['bc_total']/4000*100):.0f} %", "Objectif 4 000 t", f"{R['bc_total']:,.0f} t atteintes"),
        ("0 €", "CAPEX collectivité", "Modèle zéro investissement"),
    ]
    for col, (val, lbl, sub) in zip([c1,c2,c3,c4,c5], cards):
        with col:
            st.markdown(f'<div class="kpi-card"><div class="kpi-val">{val}</div><div class="kpi-lbl">{lbl}</div><div class="kpi-sub2">{sub}</div></div>', unsafe_allow_html=True)

    st.markdown('<div class="sec-title">Synthèse territoire</div>', unsafe_allow_html=True)
    ca, cb = st.columns([1.4, 1])

    with ca:
        items = [
            ("🏛️ Collectivité", "CC Mellois en Poitou · Melle (79500)"),
            ("👥 Population", f"{MELLOIS['territoire']['pop']:,} hab · 62 communes"),
            ("🗺️ Superficie", f"{MELLOIS['territoire']['superficie_km2']:,} km² · {MELLOIS['territoire']['densite']} hab/km²"),
            ("🍃 Déchets verts", f"{MELLOIS['dechets_verts']['tonnage_min']:,}–{MELLOIS['dechets_verts']['tonnage_max']:,} t/an collectées"),
            ("🐄 Cheptel bovin", f"{MELLOIS['cheptel']['bovins']:,} têtes · Lait + Viande"),
            ("🐷 Cheptel porcin", f"{MELLOIS['cheptel']['porcins']:,} places engraissement"),
            ("🐔 Volailles", f"{MELLOIS['cheptel']['volailles']:,} têtes (flux tournants)"),
            ("🌊 Lisiers dispo", f"{MELLOIS['cheptel']['lisiers_brut_t']/1000:.0f}k t/an brutes (Agreste)"),
            ("🌲 Forêts", f"{MELLOIS['foret_bocage']['ha_foret']:,} ha · {MELLOIS['foret_bocage']['pct_territoire']}% du territoire"),
            ("🌿 Haies bocagères", f"{MELLOIS['foret_bocage']['km_haies']:,} km linéaires (PAC BCAE 8)"),
            ("🏭 Rémanents bois", f"{MELLOIS['foret_bocage']['reamanents_ms_t']:,} t MS/an mobilisables (IGN)"),
            ("🥦 Déchets F&L", f"~{MELLOIS['fl']['tonnage_t']:,} t/an (IAA + GMS + marchés)"),
        ]
        for k, v in items:
            st.markdown(f'<div class="data-row"><span class="data-key">{k}</span><span class="data-val">{v}</span></div>', unsafe_allow_html=True)

    with cb:
        # Donut gisement
        labels = ["Déchets verts", "Lisiers (5%)", "Déchets F&L", "Bois/Bocage"]
        vals = [R['bc_dv'], R['bc_lisier'], R['bc_fl'], R['bc_bois']]
        colors = ["#00D4AA", "#00A880", "#007A5C", "#004D3A"]
        fig = go.Figure(go.Pie(
            labels=labels, values=vals, hole=0.62,
            marker=dict(colors=colors, line=dict(color="#0D1520", width=2)),
            textinfo="label+percent", textfont=dict(size=11, color="#E8EDF5"),
            hovertemplate="%{label}<br>%{value:,.0f} t biochar<extra></extra>"
        ))
        fig.add_annotation(text=f"<b>{R['bc_total']:,.0f}t</b><br><span style='font-size:11px'>biochar</span>",
            x=0.5, y=0.5, showarrow=False,
            font=dict(size=18, color="#00D4AA", family="Inter"))
        fig = fig_layout(fig, h=300)
        fig.update_layout(margin=dict(t=10,b=10,l=0,r=0),
            legend=dict(orientation="v", x=1.02, y=0.5))
        st.plotly_chart(fig, use_container_width=True)

        st.markdown(f"""
        <div class="alert-reg">
        ⚡ <b>Fenêtre réglementaire :</b><br>
        BACS janvier 2027 · GHG Protocol Land Sector Removals v1.0 jan. 2027<br>
        → Déploiement cible <b>T3 2026</b>
        </div>
        """, unsafe_allow_html=True)

# ═══════════════════════════════════════════════════════════════
# PAGE : GISEMENTS
# ═══════════════════════════════════════════════════════════════
elif page == "📊  Gisements territoire":
    st.markdown('<div class="page-title">Gisements territoire<br><span class="page-sub">Sources : SINOE/ADEME · Agreste RGA · IGN IFN · PAC BCAE</span></div>', unsafe_allow_html=True)

    # Graphe comparatif flux
    flux_names = ["🍃 Déchets verts", "🐄 Lisiers", "🥦 Déchets F&L", "🌲 Bois/Bocage"]
    flux_brut  = [R['dv_t'], R['lisier_t'], R['fl_t'], R['bois_ms']]
    flux_ms    = [R['ms_dv'], R['ms_lisier'], R['ms_fl'], R['bois_ms']]
    flux_bc    = [R['bc_dv'], R['bc_lisier'], R['bc_fl'], R['bc_bois']]

    fig = go.Figure()
    for name, vals, color, opacity in [
        ("Biomasse brute (t)", flux_brut, "#1A2840", 1),
        ("Matière sèche (t)", flux_ms, "#00A880", 0.6),
        ("Biochar produit (t)", flux_bc, "#00D4AA", 1),
    ]:
        fig.add_trace(go.Bar(
            name=name, x=flux_names, y=vals,
            marker_color=color, marker_opacity=opacity,
            text=[f"{v:,.0f}" for v in vals],
            textposition="outside", textfont=dict(color="#E8EDF5", size=9)
        ))
    fig.update_layout(barmode="group", yaxis_tickformat=",")
    fig = fig_layout(fig, h=340)
    st.plotly_chart(fig, use_container_width=True)

    st.markdown('<div class="sec-title">Détail par flux</div>', unsafe_allow_html=True)

    flux_detail = [
        {
            "icon": "🍃", "label": "Déchets verts municipaux",
            "brut": f"{R['dv_t']:,.0f} t/an",
            "ms": f"{R['ms_dv']:,.0f} t MS (−50% eau)",
            "bc": f"{R['bc_dv']:,.0f} t biochar",
            "src": f"SINOE/ADEME · {MELLOIS['dechets_verts']['tonnage_min']:,}–{MELLOIS['dechets_verts']['tonnage_max']:,} t/an · Lezay + Mougon",
            "color": "#00D4AA"
        },
        {
            "icon": "🐄", "label": f"Lisiers élevage ({lisier_pct}% du gisement)",
            "brut": f"{R['lisier_t']:,.0f} t/an brutes",
            "ms": f"{R['ms_lisier']:,.0f} t MS (−92% eau)",
            "bc": f"{R['bc_lisier']:,.0f} t biochar + {R['cr_ams']:,.0f} tCO₂ AMS-III",
            "src": f"Agreste RGA · {MELLOIS['cheptel']['bovins']:,} bovins · {MELLOIS['cheptel']['porcins']:,} porcins · {MELLOIS['cheptel']['volailles']:,} volailles",
            "color": "#00A880"
        },
        {
            "icon": "🥦", "label": "Déchets Fruits & Légumes",
            "brut": f"{R['fl_t']:,.0f} t/an brutes",
            "ms": f"{R['ms_fl']:,.0f} t MS (−75% eau)",
            "bc": f"{R['bc_fl']:,.0f} t biochar",
            "src": "IAA locales · Grande distribution · Marchés Melle/Chef-Boutonne · Coopératives",
            "color": "#007A5C"
        },
        {
            "icon": "🌲", "label": f"Bois & Bocage ({bois_pct}% mobilisé)",
            "brut": f"{R['bois_ms']:,.0f} t MS/an (déjà sec)",
            "ms": "Rémanents forestiers + élagages haies",
            "bc": f"{R['bc_bois']:,.0f} t biochar",
            "src": f"IGN IFN · {MELLOIS['foret_bocage']['ha_foret']:,} ha forêt · {MELLOIS['foret_bocage']['km_haies']:,} km haies · CRPF NA",
            "color": "#004D3A"
        },
    ]

    for f in flux_detail:
        st.markdown(f"""
        <div class="flux-card" style="border-left-color:{f['color']}">
            <div class="flux-title">{f['icon']} {f['label']}</div>
            <div class="flux-row">
                <span style="font-size:0.82rem; color:#8899AA;">Entrant : <b style="color:#E8EDF5">{f['brut']}</b> → {f['ms']} → <b style="color:{f['color']}">{f['bc']}</b></span>
            </div>
            <div class="flux-src">📍 {f['src']}</div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown('<div class="sec-title">Gisement disponible vs mobilisé</div>', unsafe_allow_html=True)
    st.markdown(progress_bar("Déchets verts", R['dv_t'], MELLOIS['dechets_verts']['tonnage_max']), unsafe_allow_html=True)
    st.markdown(progress_bar("Lisiers (sur 450k t dispo)", R['lisier_t'], MELLOIS['cheptel']['lisiers_brut_t']), unsafe_allow_html=True)
    st.markdown(progress_bar("Déchets F&L", R['fl_t'], 6000), unsafe_allow_html=True)
    st.markdown(progress_bar("Rémanents bois (MS)", R['bois_ms'], MELLOIS['foret_bocage']['reamanents_ms_t']), unsafe_allow_html=True)

# ═══════════════════════════════════════════════════════════════
# PAGE : SIMULATION
# ═══════════════════════════════════════════════════════════════
elif page == "⚗️  Simulation filière":
    st.markdown('<div class="page-title">Simulation filière pyrolyse<br><span class="page-sub">Pyrolyse lente 350–400°C · Rendement 35% MS · VM0044 + AMS-III</span></div>', unsafe_allow_html=True)

    c1, c2, c3 = st.columns(3)
    with c1:
        st.markdown(f'<div class="kpi-card"><div class="kpi-val">{R["bc_total"]:,.0f}</div><div class="kpi-lbl">t Biochar/an</div><div class="kpi-sub2">4 flux combinés</div></div>', unsafe_allow_html=True)
    with c2:
        ms_total = R['ms_dv'] + R['ms_lisier'] + R['ms_fl'] + R['bois_ms']
        st.markdown(f'<div class="kpi-card"><div class="kpi-val">{ms_total:,.0f}</div><div class="kpi-lbl">t Matière sèche/an</div><div class="kpi-sub2">Entrée pyrolyse</div></div>', unsafe_allow_html=True)
    with c3:
        brut_total = R['dv_t'] + R['lisier_t'] + R['fl_t']
        st.markdown(f'<div class="kpi-card"><div class="kpi-val">{brut_total:,.0f}</div><div class="kpi-lbl">t Biomasse brute/an</div><div class="kpi-sub2">Avant séchage</div></div>', unsafe_allow_html=True)

    st.markdown('<div class="sec-title">Cascade de transformation</div>', unsafe_allow_html=True)

    # Sankey simplifié → barres cascade
    etapes = ["Biomasse brute", "Après séchage (MS)", "Biochar produit", "CO₂ séquestré (t)"]
    vals_cascade = [
        R['dv_t'] + R['lisier_t'] + R['fl_t'] + R['bois_ms'],
        R['ms_dv'] + R['ms_lisier'] + R['ms_fl'] + R['bois_ms'],
        R['bc_total'],
        R['co2_total']
    ]
    colors_cascade = ["#1A2840", "#00A880", "#00D4AA", "#00FF88"]

    fig = go.Figure(go.Bar(
        x=etapes, y=vals_cascade,
        marker_color=colors_cascade,
        text=[f"{v:,.0f}" for v in vals_cascade],
        textposition="outside", textfont=dict(color="#00D4AA", size=12)
    ))
    fig.update_layout(showlegend=False, yaxis_tickformat=",")
    fig = fig_layout(fig, h=300)
    st.plotly_chart(fig, use_container_width=True)

    st.markdown('<div class="sec-title">Crédits carbone multi-méthodologie</div>', unsafe_allow_html=True)
    ca, cb = st.columns(2)

    with ca:
        cr_items = [
            ("VM0044 — Séquestration biochar", R['co2_vm0044'], f"{p_vm}€/tCO₂", R['rev_vm']),
            ("AMS-III — Évitement lisiers", R['cr_ams'], f"{p_am}€/tCO₂", R['rev_ams']),
            ("VM0042 — Sol (potentiel)", R['bc_total'] * 0.15, f"25€/tCO₂ est.", R['bc_total'] * 0.15 * 25),
        ]
        for name, tco2, prix, rev in cr_items:
            st.markdown(f"""
            <div class="flux-card">
                <div class="flux-title">📜 {name}</div>
                <div class="flux-row">
                    <span class="flux-val">{tco2:,.0f} tCO₂eq/an</span>
                    <span style="color:#8899AA;font-size:0.8rem;">{prix} → <b style="color:#00D4AA">{rev/1000:.0f}k€</b></span>
                </div>
            </div>
            """, unsafe_allow_html=True)

    with cb:
        labels = ["VM0044", "AMS-III", "Vente biochar"]
        vals_r = [R['rev_vm'], R['rev_ams'], R['rev_bc']]
        colors_r = ["#00D4AA", "#00A880", "#007A5C"]
        fig = go.Figure(go.Pie(
            labels=labels, values=vals_r, hole=0.58,
            marker=dict(colors=colors_r, line=dict(color="#0D1520", width=2)),
            textinfo="label+percent", textfont=dict(size=11),
        ))
        fig.add_annotation(text=f"<b>{R['rev_total']/1e6:.2f}M€</b>",
            x=0.5, y=0.5, showarrow=False,
            font=dict(size=20, color="#00D4AA", family="Inter"))
        fig = fig_layout(fig, h=280)
        fig.update_layout(margin=dict(t=10,b=10,l=0,r=10),
            legend=dict(orientation="h", x=0, y=-0.1))
        st.plotly_chart(fig, use_container_width=True)

# ═══════════════════════════════════════════════════════════════
# PAGE : BUSINESS CASE
# ═══════════════════════════════════════════════════════════════
elif page == "💰  Business case":
    st.markdown('<div class="page-title">Business Case<br><span class="page-sub">Modèle économique filière biochar · Mellois en Poitou</span></div>', unsafe_allow_html=True)

    c1, c2, c3, c4 = st.columns(4)
    kpis = [
        (f"{R['rev_bc']/1000:.0f}k€", "Vente biochar", f"{R['bc_total']:,.0f}t × {p_bc}€"),
        (f"{R['rev_vm']/1000:.0f}k€", "Crédits VM0044", f"{R['co2_vm0044']:,.0f}t × {p_vm}€"),
        (f"{R['rev_ams']/1000:.0f}k€", "Crédits AMS-III", f"{R['cr_ams']:,.0f}t × {p_am}€"),
        (f"{R['rev_total']/1e6:.2f}M€", "TOTAL revenus", "Annuel en régime"),
    ]
    for col, (val, lbl, sub) in zip([c1,c2,c3,c4], kpis):
        with col:
            st.markdown(f'<div class="kpi-card"><div class="kpi-val-sm">{val}</div><div class="kpi-lbl">{lbl}</div><div class="kpi-sub2">{sub}</div></div>', unsafe_allow_html=True)

    st.markdown('<div class="sec-title">Répartition revenus détaillée</div>', unsafe_allow_html=True)
    ca, cb = st.columns([1.2, 1])

    with ca:
        rev_rows = [
            ("Vente biochar EBC certifié", R['bc_total'], f"{p_bc} €/t", R['rev_bc']),
            ("Crédits carbone VM0044 (Puro.earth)", R['co2_vm0044'], f"{p_vm} €/tCO₂", R['rev_vm']),
            ("Crédits AMS-III évitement lisiers", R['cr_ams'], f"{p_am} €/tCO₂", R['rev_ams']),
        ]
        for name, vol, prix, rev in rev_rows:
            pct = rev / R['rev_total'] * 100
            st.markdown(f"""
            <div class="data-row">
                <span class="data-key">{name}</span>
                <span class="data-val">
                    {vol:,.0f} u. × {prix} = <span class="data-val-teal">{rev/1000:.0f}k€</span>
                    <span style="color:#556677;font-size:0.75rem;"> ({pct:.0f}%)</span>
                </span>
            </div>
            """, unsafe_allow_html=True)

        st.markdown(f"""
        <div class="data-row" style="margin-top:12px; padding-top:12px; border-top: 1px solid #00D4AA44;">
            <span style="font-weight:700;color:#E8EDF5;">TOTAL REVENUS ANNUELS</span>
            <span class="data-val-teal" style="font-size:1.1rem;">{R['rev_total']/1e6:.3f} M€</span>
        </div>
        """, unsafe_allow_html=True)

    with cb:
        st.markdown('<div class="sec-title" style="margin-top:0">Retombées collectivité</div>', unsafe_allow_html=True)
        coll_items = [
            ("Économie traitement DV", f"{R['eco_dv']/1000:.0f}k€/an", "80€/t évité"),
            ("Part revenus crédits (15%)", f"{R['part_coll']/1000:.0f}k€/an", "Négociable"),
            ("CO₂ séquestrés", f"{R['co2_total']:,.0f} tCO₂eq", "Bilan territoire"),
            ("Emplois directs (est.)", "4–6 ETP", "Exploitation + logistique"),
            ("Statut territorial", "1er EPCI rural MRV", "Nouvelle-Aquitaine"),
            ("CAPEX collectivité", "0 €", "Modèle apport terrain"),
        ]
        for k, v, sub in coll_items:
            st.markdown(f"""
            <div class="data-row">
                <span class="data-key">{k}</span>
                <span style="text-align:right;">
                    <span class="data-val-teal">{v}</span><br>
                    <span style="color:#556677;font-size:0.72rem;">{sub}</span>
                </span>
            </div>
            """, unsafe_allow_html=True)

    st.markdown('<div class="sec-title">Financement non-dilutif disponible</div>', unsafe_allow_html=True)
    fc1, fc2, fc3, fc4 = st.columns(4)
    fonds = [
        ("GAL LEADER", "Nouvelle-Aquitaine", "Projet rural territorial"),
        ("BPI Prototypes", "Agricoles", "Innovation agri"),
        ("France 2030", "Décarbonation", "Bioéconomie circulaire"),
        ("ADEME Décarb'", "Flash", "Transition industrielle"),
    ]
    for col, (name, prog, desc) in zip([fc1,fc2,fc3,fc4], fonds):
        with col:
            st.markdown(f'<div class="kpi-card" style="padding:14px;"><div style="color:#00D4AA;font-weight:700;font-size:0.85rem;">{name}</div><div style="color:#8899AA;font-size:0.75rem;margin-top:4px;">{prog}</div><div style="color:#556677;font-size:0.72rem;margin-top:2px;">{desc}</div></div>', unsafe_allow_html=True)

# ═══════════════════════════════════════════════════════════════
# PAGE : PROJECTION 5 ANS
# ═══════════════════════════════════════════════════════════════
elif page == "📈  Projection 5 ans":
    st.markdown('<div class="page-title">Projection 5 ans<br><span class="page-sub">Montée en puissance progressive 2025–2030</span></div>', unsafe_allow_html=True)

    years = [2025, 2026, 2027, 2028, 2029, 2030]
    ramp  = [0.10, 0.30, 0.60, 0.80, 0.95, 1.00]

    bc_proj  = [R['bc_total'] * r for r in ramp]
    co2_proj = [R['co2_total'] * r for r in ramp]
    rev_proj = [R['rev_total'] * r / 1e6 for r in ramp]

    fig = go.Figure()
    fig.add_trace(go.Bar(
        x=years, y=bc_proj, name="Biochar (t/an)",
        marker_color="rgba(0,212,170,0.2)",
        text=[f"{v:,.0f}t" for v in bc_proj],
        textposition="outside", textfont=dict(color="#00D4AA", size=10),
        yaxis="y"
    ))
    fig.add_trace(go.Scatter(
        x=years, y=rev_proj, name="Revenus (M€)",
        line=dict(color="#00D4AA", width=3),
        mode="lines+markers+text",
        marker=dict(size=9, color="#00D4AA"),
        text=[f"{v:.2f}M€" for v in rev_proj],
        textposition="top center", textfont=dict(color="#00D4AA", size=10),
        yaxis="y2"
    ))
    fig.update_layout(
        yaxis=dict(title="Biochar (t)", tickformat=",", gridcolor="#1A2840"),
        yaxis2=dict(title="Revenus (M€)", overlaying="y", side="right", gridcolor="rgba(0,0,0,0)"),
    )
    fig = fig_layout(fig, h=340)
    st.plotly_chart(fig, use_container_width=True)

    st.markdown('<div class="sec-title">Tableau de projection</div>', unsafe_allow_html=True)
    df = pd.DataFrame({
        "Année": years,
        "Rampe": [f"{r*100:.0f}%" for r in ramp],
        "Biochar (t)": [f"{v:,.0f}" for v in bc_proj],
        "CO₂ certifié (t)": [f"{R['co2_total']*r:,.0f}" for r in ramp],
        "Revenus (€)": [f"{R['rev_total']*r:,.0f}" for r in ramp],
        "Cumul CO₂ (t)": [f"{sum(co2_proj[:i+1]):,.0f}" for i in range(len(ramp))],
        "Cumul revenus (€)": [f"{sum([R['rev_total']*r for r in ramp[:i+1]]):,.0f}" for i in range(len(ramp))],
    })
    st.dataframe(df, use_container_width=True, hide_index=True)

    st.markdown('<div class="sec-title">Jalons clés</div>', unsafe_allow_html=True)
    milestones = [
        ("T3 2026", "🏗️", "Signature accord partenarial · Réservation terrain · Dépôt LEADER"),
        ("T4 2026", "⚙️", "Installation GX1000 · Démarrage collecte lisiers + DV · Pilote MRV"),
        ("T1 2027", "📜", "Première certification VM0044 · Entrée en vigueur BACS · GHG Protocol"),
        ("T2 2027", "💰", "Première vente biochar + crédits · Dashboard MRV live collectivité"),
        ("2028", "📈", "Montée 80% capacité · Extension flux F&L · Certification Puro.earth"),
        ("2030", "🚀", "Régime plein · Réplication modèle sur EPCI voisins Nouvelle-Aquitaine"),
    ]
    for date, icon, desc in milestones:
        st.markdown(f"""
        <div class="flux-card" style="padding:12px 18px; margin-bottom:6px;">
            <div style="display:flex; align-items:center; gap:12px;">
                <span style="color:#00D4AA;font-family:'JetBrains Mono',monospace;font-size:0.8rem;min-width:60px;">{date}</span>
                <span style="font-size:1.2rem;">{icon}</span>
                <span style="color:#E8EDF5;font-size:0.85rem;">{desc}</span>
            </div>
        </div>
        """, unsafe_allow_html=True)

# ═══════════════════════════════════════════════════════════════
# PAGE : MODÈLE PARTENARIAL
# ═══════════════════════════════════════════════════════════════
elif page == "🤝  Modèle partenarial":
    st.markdown('<div class="page-title">Modèle partenarial<br><span class="page-sub">Zéro CAPEX collectivité · Territoire pilote Nouvelle-Aquitaine</span></div>', unsafe_allow_html=True)

    c1, c2, c3 = st.columns(3)
    partners = [
        ("#00D4AA", "🏗️ REKARBON apporte", [
            "Technologie pyrolyse GX1000 (Guoxin)",
            "MRV certifié Ed25519 + SHA-256 hash-chain",
            "Certification VM0044 / AMS-III / EBC",
            "Financement total équipement",
            "Opération + maintenance unités",
            "Dashboard MRV temps réel",
            "Certification Puro.earth / Gold Standard",
            "Reporting CSRD / ISO 14064 automatisé",
        ]),
        ("#00A880", "🏛️ Collectivité apporte", [
            "Terrain site(s) pyrolyse",
            "Flux déchets verts existants (coût évité)",
            "Réseau partenaires locaux",
            "Portage politique territorial",
            "Accès coopératives agricoles",
            "Soutien dossiers subventions LEADER",
            "Communication territoire décarboné",
            "Zéro investissement financier",
        ]),
        ("#007A5C", "🌾 Filières apportent", [
            "Éleveurs : lisiers/fumiers bovins/porcins",
            "IAA / GMS : déchets F&L",
            "CRPF / ONF : rémanents forestiers",
            "Haies bocagères : élagages PAC BCAE",
            "Océalia / Terrena : logistique amont",
            "FDSEA 79 : réseau agricole",
            "Coopératives : contractualisation volumes",
            "Accord-cadre FNSEA (380k agriculteurs)",
        ]),
    ]
    for col, (color, title, items) in zip([c1,c2,c3], partners):
        with col:
            items_html = "".join([f'<div class="partner-item">{i}</div>' for i in items])
            st.markdown(f"""
            <div class="partner-card" style="border-top:3px solid {color};">
                <div class="partner-title" style="color:{color};">{title}</div>
                {items_html}
            </div>
            """, unsafe_allow_html=True)

    st.markdown('<div class="sec-title">Flux valeur territoire</div>', unsafe_allow_html=True)

    fig = go.Figure()
    acteurs = ["Éleveurs\n(lisiers)", "IAA/GMS\n(F&L)", "Forêt/Bocage\n(bois)", "Collectivité\n(DV)"]
    apports = [R['bc_lisier'], R['bc_fl'], R['bc_bois'], R['bc_dv']]
    retours = [R['cr_ams']*p_am/1000, R['rev_bc']*0.05/1000, R['rev_bc']*0.05/1000, R['eco_dv']/1000 + R['part_coll']/1000]

    fig.add_trace(go.Bar(name="Biochar produit (t)", x=acteurs, y=apports,
        marker_color="#00D4AA", yaxis="y"))
    fig.add_trace(go.Bar(name="Retombée acteur (k€)", x=acteurs, y=retours,
        marker_color="rgba(0,168,128,0.47)", yaxis="y2"))
    fig.update_layout(
        barmode="group",
        yaxis=dict(title="Biochar (t)", gridcolor="#1A2840"),
        yaxis2=dict(title="Retombée (k€)", overlaying="y", side="right", gridcolor="rgba(0,0,0,0)"),
    )
    fig = fig_layout(fig, h=300)
    st.plotly_chart(fig, use_container_width=True)

    st.markdown(f"""
    <div class="alert-reg">
    💡 <b>Modèle réplication :</b> Mellois en Poitou = territoire pilote. 
    Succès → blueprint déployable sur les EPCI ruraux de Nouvelle-Aquitaine (~50 EPCI éligibles, 
    potentiel ×50 volumes biochar). Levier : <b>GAL LEADER + Région Nouvelle-Aquitaine</b>.
    </div>
    """, unsafe_allow_html=True)

# ═══════════════════════════════════════════════════════════════
# PAGE : ARCHITECTURE MRV
# ═══════════════════════════════════════════════════════════════
elif page == "🔐  Architecture MRV":
    st.markdown('<div class="page-title">Architecture MRV REKARBON<br><span class="page-sub">7 niveaux · Ed25519 · Hash-chain · ISO 14064 · ISO 14065</span></div>', unsafe_allow_html=True)

    levels = [
        ("N1", "CAPTEURS TERRAIN", "Capteurs température/humidité/masse · IoT I2C Modbus · MQTT · Pyromètre GX1000", "Mesure pyrolyse + pesée biochar en continu"),
        ("N2", "PI#1 — EDGE COLLECTOR", "Raspberry Pi 5 · Ed25519 signing · SHA-256 hash-chain locale · AES-256 stockage", "Chaque mesure signée cryptographiquement à la source"),
        ("N3", "PI#2 — VALIDATOR", "Double hash validation · TLS 1.3 mutual · Certificate pinning · Anomaly detection", "Vérification croisée indépendante avant remontée"),
        ("N4", "DT-REC — MRV CALCULATOR", "Calcul VM0044/AMS-III · Proof Pack généré · Audit trail immuable · Double Vetting", "Certification crédits carbone avec preuve mathématique"),
        ("N5", "DT-SEQ — TOKEN ENGINE", "ERC-3643 tokens · Multi-Sig CEO+CTO · KYC/AML · Whitelist DT-REC · Puro.earth API", "Tokenisation crédits et accès marketplace"),
        ("N6", "DT-COM — AUDIT MIRROR", "Base lecture seule · Role Windows (Verra/ONU/Client) · Chiffrement at-rest · Backup géo", "Audit regulateurs · Rapports CSRD/ISO 14064"),
        ("N7", "MARKETPLACE", "Puro.earth · Gold Standard · Verra Registry · CBAM EU · Client Dashboard", "Trading · Retirement · Conformité réglementaire"),
    ]

    colors_arch = ["#004D3A", "#005A44", "#006A50", "#007A5C", "#008A68", "#009A74", "#00D4AA"]
    for i, (lvl, name, tech, role) in enumerate(levels):
        st.markdown(f"""
        <div class="arch-node" style="border-left-color:{colors_arch[i]};">
            <div class="arch-level">{lvl}</div>
            <div>
                <div class="arch-name">{name}</div>
                <div class="arch-desc" style="color:{colors_arch[i]};">{tech}</div>
                <div class="arch-desc">{role}</div>
            </div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown('<div class="sec-title">Spécificités secteur Mellois — Biochar</div>', unsafe_allow_html=True)
    ca, cb = st.columns(2)

    with ca:
        specs = [
            ("Secteur MNEMOSYNE", "WM-BIO-FR-79 · Waste Biomass Valorisation"),
            ("Protocole Phoenix", "Modbus RTU → GX1000 · 17.5kW · 500–700°C"),
            ("Capteurs N1", "Température four · Masse entrée/sortie · Humidité biomasse"),
            ("Fréquence mesure", "Toutes 30 secondes · ~2 880 points/jour"),
            ("Hash-chain", "SHA-256 · Bloc lié au précédent · Tamper-evident"),
            ("Signature Ed25519", "Clé privée Pi#1 · Vérifiable par n'importe qui"),
            ("Certification", "VM0044 v2.0 · AMS-III.D · EBC European Biochar"),
            ("Registre", "Puro.earth · Gold Standard Registry"),
        ]
        for k, v in specs:
            st.markdown(f'<div class="data-row"><span class="data-key">{k}</span><span class="data-val">{v}</span></div>', unsafe_allow_html=True)

    with cb:
        st.markdown("""
        <div class="cert-block" style="font-size:0.68rem;">
REKARBON · ARCHITECTURE SÉCURITÉ<br>
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━<br>
<span style="color:#E8EDF5;">Couche 1 — TERRAIN</span><br>
  Ed25519 sign() ← privkey_pi1<br>
  SHA256(data + prev_hash) → block<br>
<br>
<span style="color:#E8EDF5;">Couche 2 — TRANSPORT</span><br>
  TLS 1.3 + Mutual TLS Pi1↔Pi2<br>
  Certificate pinning<br>
<br>
<span style="color:#E8EDF5;">Couche 3 — CERTIFICATION</span><br>
  verify(sig, pubkey_pi1) → True<br>
  calc_vm0044(ms, yield) → credits<br>
  ProofPack(hash, sig, credits)<br>
<br>
<span style="color:#E8EDF5;">Couche 4 — TOKEN</span><br>
  MultiSig(CEO_key, CTO_key)<br>
  ERC3643.mint(credits, proof)<br>
<br>
<span style="color:#E8EDF5;">GreenLoop vs REKARBON</span><br>
  GreenLoop : déclaratif → falsifiable<br>
  REKARBON  : cryptographique → inaltérable
        </div>
        """, unsafe_allow_html=True)

# ═══════════════════════════════════════════════════════════════
# PAGE : CERTIFICATION
# ═══════════════════════════════════════════════════════════════
elif page == "📜  Certification":
    st.markdown('<div class="page-title">Certificat MRV<br><span class="page-sub">Preuve cryptographique · Ed25519 · SHA-256 · Temps réel</span></div>', unsafe_allow_html=True)

    ts = NOW.strftime("%Y-%m-%dT%H:%M:%SZ")
    cert_id = f"MELL-{NOW.strftime('%Y%m%d')}-BIO-{int(NOW.timestamp()) % 10000:04d}"

    st.markdown(f"""
    <div class="cert-block">
╔══════════════════════════════════════════════════════════════════════════╗<br>
║  REKARBON CERTIFICATION PROOF — MELLOIS EN POITOU (FR-79)               ║<br>
╠══════════════════════════════════════════════════════════════════════════╣<br>
<br>
<span class="cert-line-white">CERT_ID      :</span> {cert_id}<br>
<span class="cert-line-white">TIMESTAMP    :</span> {ts}<br>
<span class="cert-line-white">ISSUER       :</span> REKARBON / OLYA SAS · SIREN 945 090 413<br>
<span class="cert-line-white">TERRITOIRE   :</span> CC Mellois en Poitou · 79500 Melle · FR<br>
<span class="cert-line-white">SUPERFICIE   :</span> 1 292 km² · 62 communes · 48 000 habitants<br>
<span class="cert-line-white">REGION       :</span> Nouvelle-Aquitaine · Deux-Sèvres (79)<br>
<br>
<span class="cert-line-dim">━━━━━━━━━━━━━━━━━━━━━━━ FLUX BIOMASSE ━━━━━━━━━━━━━━━━━━━━━━━━</span><br>
<span class="cert-line-white">[1] Déchets verts        :</span> {R['dv_t']:>10,.0f} t brut → {R['ms_dv']:>8,.0f} t MS → <b>{R['bc_dv']:>6,.0f} t biochar</b><br>
<span class="cert-line-white">[2] Lisiers élevage      :</span> {R['lisier_t']:>10,.0f} t brut → {R['ms_lisier']:>8,.0f} t MS → <b>{R['bc_lisier']:>6,.0f} t biochar</b><br>
<span class="cert-line-white">[3] Déchets F&L          :</span> {R['fl_t']:>10,.0f} t brut → {R['ms_fl']:>8,.0f} t MS → <b>{R['bc_fl']:>6,.0f} t biochar</b><br>
<span class="cert-line-white">[4] Bois / Bocage (MS)   :</span> {R['bois_ms']:>10,.0f} t MS  →          —  → <b>{R['bc_bois']:>6,.0f} t biochar</b><br>
<span class="cert-line-dim">──────────────────────────────────────────────────────────────────────</span><br>
<span class="cert-line-white">    TOTAL BIOCHAR        :</span> <b>{R['bc_total']:>10,.0f} t/an</b><br>
<br>
<span class="cert-line-dim">━━━━━━━━━━━━━━━━━━━━━━ CRÉDITS CARBONE ━━━━━━━━━━━━━━━━━━━━━━━</span><br>
<span class="cert-line-white">VM0044 séquestration     :</span> {R['co2_vm0044']:>10,.0f} tCO₂eq/an  @ {p_vm}€ → {R['rev_vm']:>10,.0f} €<br>
<span class="cert-line-white">AMS-III évitement lisier :</span> {R['cr_ams']:>10,.0f} tCO₂eq/an  @ {p_am}€ → {R['rev_ams']:>10,.0f} €<br>
<span class="cert-line-white">Vente biochar EBC        :</span> {R['bc_total']:>10,.0f} t/an       @ {p_bc}€ → {R['rev_bc']:>10,.0f} €<br>
<span class="cert-line-dim">──────────────────────────────────────────────────────────────────────</span><br>
<span class="cert-line-white">    TOTAL CO₂ CERTIFIÉ  :</span> <b>{R['co2_total']:>10,.0f} tCO₂eq/an</b><br>
<span class="cert-line-white">    TOTAL REVENUS        :</span> <b>{R['rev_total']:>10,.0f} €/an</b><br>
<br>
<span class="cert-line-dim">━━━━━━━━━━━━━━━━━━━━━━━━━━ STANDARDS ━━━━━━━━━━━━━━━━━━━━━━━━━</span><br>
<span class="cert-line-white">METHODOLOGIES :</span> VM0044 v2.0 · AMS-III.D · ISO 14064 · ISO 14065 · EBC<br>
<span class="cert-line-white">REGISTRES     :</span> Puro.earth · Gold Standard Registry · Verra VCS<br>
<span class="cert-line-white">MNEMOSYNE     :</span> Secteur WM-BIO-FR-79 · 93 989 blocs · 463 secteurs<br>
<span class="cert-line-white">PHOENIX       :</span> Adaptateur Modbus RTU GX1000 · 152 protocoles industriels<br>
<span class="cert-line-white">CRYPTO        :</span> Ed25519 · SHA-256 Hash-chain · Multi-Sig CEO+CTO<br>
<span class="cert-line-white">INFRA         :</span> Dual Raspberry Pi 5 · BigQuery DT-REC · ERC-3643 DT-SEQ<br>
<br>
<span class="cert-line-dim">━━━━━━━━━━━━━━━━━━━━━━━ PROOF OF INTEGRITY ━━━━━━━━━━━━━━━━━━━━</span><br>
<span class="cert-line-white">SHA-256 HASH  :</span> {H[:32]}<br>
               {H[32:]}<br>
<br>
╚══════════════════════════════════════════════════════════════════════════╝<br>
<span class="cert-line-dim">REKARBON / OLYA SAS · Paris + La Réunion · www.rekarbon.com</span>
    </div>
    """, unsafe_allow_html=True)

    st.markdown(f"""
    <div class="alert-reg" style="margin-top:16px;">
    ✅ <b>Preuve cryptographique :</b> Chaque tonne de biochar produite est tracée depuis le capteur terrain 
    (Ed25519 signé), validée par double hash-chain, certifiée par DT-REC, et tokenisée ERC-3643. 
    Le certificat ci-dessus est généré en temps réel depuis les paramètres de simulation.
    </div>
    """, unsafe_allow_html=True)

