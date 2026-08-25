# -*- coding: utf-8 -*-
"""
Génère le classeur « Planning — nouvelle DA » (Google Sheets via import xlsx).

Principe : sur chaque onglet mensuel, UNE SEULE cellule se modifie — la date de la
première « Semaine du » (A3). Tout le reste est calculé par formules :
  - le mois/année du titre (dérivé de la fin de la 1re semaine, qui contient
    toujours le 1er du mois) ;
  - les dates de début/fin des 5 semaines (calées sur le lundi, même si on
    saisit le 1er du mois au lieu d'un lundi) ;
  - les dates du second tableau (miroir du premier) ;
  - les totaux mensuels (somme des totaux hebdo).
"""
import datetime as dt
from openpyxl import Workbook
from openpyxl.comments import Comment
from openpyxl.formatting.rule import Rule
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.styles.differential import DifferentialStyle
from openpyxl.utils import get_column_letter

# ---------------------------------------------------------------- palette
INK = "0F172A"          # bandeau titre
HEADER = "1E293B"       # ligne d'en-tête
SUBTLE = "F8FAFC"       # colonnes dates / total
BORDER = "CBD5E1"
CATS = {                # (fond, texte, italique)
    "RH":    ("E2E8F0", "475569", False),
    "CP":    ("BFDBFE", "1E3A8A", False),
    "Férié": ("FECACA", "991B1B", False),
    "Récup": ("BBF7D0", "14532D", False),
    "Mois":  ("F1F5F9", "94A3B8", True),   # Mois précédent / Mois suivant
    "ECOLE": ("FEF3C7", "92400E", False),
}

DAYS = ["Lundi", "Mardi", "Mercredi", "Jeudi", "Vendredi", "Samedi", "Dimanche"]
MONTHS_FR = ["JANVIER", "FÉVRIER", "MARS", "AVRIL", "MAI", "JUIN", "JUILLET",
             "AOÛT", "SEPTEMBRE", "OCTOBRE", "NOVEMBRE", "DÉCEMBRE"]

thin = Side(style="thin", color=BORDER)
med = Side(style="medium", color=INK)
box = Border(left=thin, right=thin, top=thin, bottom=thin)

ALYSON = [
    (["Mois précédent", "9h - 13h 16h - 20h", "9h - 13h 16h - 20h", "12h - 20h",
      "14H30 - 19H30", "9h - 12h", "RH"], 32),
    (["8H - 13H 16H - 20H", "9h - 13h 16h - 20h", "9h - 13h 16h - 20h", "12h - 20h",
      "15H30 - 19H30", "9h - 12h", "RH"], 40),
    (["8H - 13H 16H - 20H", "9h - 13h 16h - 20h", "9h - 13h 16h - 20h", "12h - 20h",
      "13h - 20h", "RH", "RH"], 40),
    (["8H - 16H", "9h - 13h 15h - 20h", "9h - 13h 15h - 20h", "12h - 20h",
      "12h - 20h", "RH", "RH"], 42),
    (["8H - 16H", "9h - 13h 15h - 20h", "9h - 13h 15h - 20h", "Mois suivant",
      "Mois suivant", "Mois suivant", "RH"], 26),
]
ALAN = [
    (["Mois précédent", "9h - 13h 16h - 20h", "9h - 13h 16h - 20h",
      "10h - 13h 15h - 20h", "14H30 - 19H30", "9h - 12h", "RH"], 32),
    (["ECOLE", "ECOLE", "ECOLE", "ECOLE", "ECOLE", "9h - 12h", "RH"], 3),
    (["16H - 20H", "13h - 20h", "15h - 20h", "ECOLE", "ECOLE", "9h - 12h", "RH"], 19),
    (["16H - 20H", "13h - 20h", "15h - 20h", "ECOLE", "ECOLE", "9h - 12h", "RH"], 19),
    (["16H - 20H", "13h - 20h", "15h - 20h", "Mois suivant", "Mois suivant",
      "Mois suivant", "RH"], 16),
]


def cat_of(text):
    if not isinstance(text, str):
        return None
    if "Mois précédent" in text or "Mois suivant" in text:
        return "Mois"
    for key in ("Férié", "Récup", "ECOLE", "CP", "RH"):
        if key == text.strip() or (key in ("Férié", "Récup", "ECOLE") and key in text):
            return key
    return None


def style_day_cell(cell):
    cell.border = box
    cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
    cat = cat_of(cell.value)
    if cat:
        fill, color, italic = CATS[cat]
        cell.fill = PatternFill("solid", start_color=fill)
        cell.font = Font(name="Arial", size=10, color=color, italic=italic)
    else:
        cell.font = Font(name="Arial", size=10, color=INK)


def header_row(ws, row, signature):
    ws.merge_cells(start_row=row, start_column=1, end_row=row, end_column=2)
    labels = ["Semaine du", ""] + DAYS + ["Total heures semaine", f"Signature {signature}"]
    for col, label in enumerate(labels, start=1):
        c = ws.cell(row=row, column=col)
        if label:
            c.value = label
        c.fill = PatternFill("solid", start_color=HEADER)
        c.font = Font(name="Arial", size=10, bold=True, color="FFFFFF")
        c.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
        c.border = box
    ws.row_dimensions[row].height = 28


def week_block(ws, first_row, data, mirror_of=None):
    """5 lignes de semaine. mirror_of = ligne de départ du bloc source (2e tableau)."""
    for i, (hours, total) in enumerate(data):
        r = first_row + i
        a, b = ws.cell(row=r, column=1), ws.cell(row=r, column=2)
        if mirror_of is None:
            if i == 0:
                # A3 = cellule pilote (valeur saisie ailleurs)
                b.value = '=IF($A$3="","",$A$3-WEEKDAY($A$3,3)+6)'
            else:
                a.value = f'=IF(B{r-1}="","",B{r-1}+1)'
                b.value = f'=IF(A{r}="","",A{r}+6)'
        else:
            src = mirror_of + i
            a.value = f'=IF(A{src}="","",A{src})'
            b.value = f'=IF(B{src}="","",B{src})'
        for c in (a, b):
            c.number_format = "DD/MM/YYYY"
            c.fill = PatternFill("solid", start_color=SUBTLE)
            c.font = Font(name="Arial", size=10, bold=True, color=INK)
            c.alignment = Alignment(horizontal="center", vertical="center")
            c.border = box
        for j, txt in enumerate(hours):
            cell = ws.cell(row=r, column=3 + j, value=txt)
            style_day_cell(cell)
        t = ws.cell(row=r, column=10, value=total)
        t.number_format = "0"
        t.fill = PatternFill("solid", start_color=SUBTLE)
        t.font = Font(name="Arial", size=10, bold=True, color=INK)
        t.alignment = Alignment(horizontal="center", vertical="center")
        t.border = box
        sig = ws.cell(row=r, column=11)
        sig.border = box
        ws.row_dimensions[r].height = 32
    # ligne TOTAL MOIS
    r = first_row + len(data)
    lab = ws.cell(row=r, column=9, value="TOTAL MOIS")
    lab.font = Font(name="Arial", size=10, bold=True, color=INK)
    lab.alignment = Alignment(horizontal="right", vertical="center")
    tot = ws.cell(row=r, column=10,
                  value=f"=SUM(J{first_row}:J{first_row + len(data) - 1})")
    tot.number_format = "0"
    tot.fill = PatternFill("solid", start_color=INK)
    tot.font = Font(name="Arial", size=11, bold=True, color="FFFFFF")
    tot.alignment = Alignment(horizontal="center", vertical="center")
    tot.border = box
    ws.row_dimensions[r].height = 24


def add_conditional_formats(ws):
    ranges = "C3:I7 C12:I16"
    rules = [("Mois", 'NOT(ISERROR(SEARCH("Mois",C3)))'),
             ("Férié", 'NOT(ISERROR(SEARCH("Férié",C3)))'),
             ("Récup", 'NOT(ISERROR(SEARCH("Récup",C3)))'),
             ("ECOLE", 'NOT(ISERROR(SEARCH("ECOLE",C3)))'),
             ("CP", 'EXACT(TRIM(C3),"CP")'),
             ("RH", 'EXACT(TRIM(C3),"RH")')]
    for cat, formula in rules:
        fill, color, italic = CATS[cat]
        dxf = DifferentialStyle(fill=PatternFill(bgColor=fill),
                                font=Font(color=color, italic=italic))
        rule = Rule(type="expression", dxf=dxf, stopIfTrue=True, formula=[formula])
        ws.conditional_formatting.add(ranges, rule)


def build_sheet(wb, name, anchor, tab_color):
    ws = wb.create_sheet(name)
    ws.sheet_properties.tabColor = tab_color
    ws.sheet_view.showGridLines = False

    widths = {1: 12, 2: 12, 10: 10, 11: 14}
    for col in range(1, 12):
        ws.column_dimensions[get_column_letter(col)].width = widths.get(col, 17.5)

    # titre
    ws.merge_cells("A1:K1")
    months = ",".join(f'"{m}"' for m in MONTHS_FR)
    t = ws.cell(row=1, column=1)
    t.value = ('=IF(B3="","PLANNING","PLANNING  —  "'
               f'&CHOOSE(MONTH(B3),{months})&" "&YEAR(B3))')
    t.fill = PatternFill("solid", start_color=INK)
    t.font = Font(name="Arial", size=15, bold=True, color="FFFFFF")
    t.alignment = Alignment(horizontal="center", vertical="center")
    for col in range(1, 12):
        ws.cell(row=1, column=col).fill = PatternFill("solid", start_color=INK)
    ws.row_dimensions[1].height = 38

    header_row(ws, 2, "ALYSON")
    week_block(ws, 3, ALYSON)
    ws.cell(row=3, column=1).value = anchor  # cellule pilote

    header_row(ws, 11, "ALAN")
    week_block(ws, 12, ALAN, mirror_of=3)

    # légende
    ws.merge_cells("A19:B19")
    leg = ws.cell(row=19, column=1, value="LÉGENDE")
    leg.font = Font(name="Arial", size=10, bold=True, color=INK)
    leg.alignment = Alignment(horizontal="left", vertical="center")
    chips = [("Heures travaillées", None), ("RH (repos)", "RH"), ("CP (congés)", "CP"),
             ("Férié", "Férié"), ("Récup", "Récup"), ("École", "ECOLE"),
             ("Autre mois", "Mois")]
    for j, (label, cat) in enumerate(chips):
        c = ws.cell(row=20, column=3 + j, value=label)
        c.border = box
        c.alignment = Alignment(horizontal="center", vertical="center")
        if cat:
            fill, color, italic = CATS[cat]
            c.fill = PatternFill("solid", start_color=fill)
            c.font = Font(name="Arial", size=9, color=color, italic=italic)
        else:
            c.font = Font(name="Arial", size=9, color=INK)
    ws.row_dimensions[20].height = 22

    # mode d'emploi
    ws.merge_cells("A22:K22")
    info = ws.cell(row=22, column=1, value=(
        "💡  Changez uniquement la première date « Semaine du » (cellule A3) : "
        "le mois du titre, toutes les dates et les totaux se mettent à jour "
        "automatiquement."))
    info.font = Font(name="Arial", size=9, italic=True, color="64748B")
    info.alignment = Alignment(horizontal="left", vertical="center")

    add_conditional_formats(ws)
    ws.page_setup.orientation = "landscape"
    ws.page_setup.fitToWidth = 1
    ws.page_setup.fitToHeight = 0
    ws.sheet_properties.pageSetUpPr.fitToPage = True
    return ws


wb = Workbook()
wb.remove(wb.active)
build_sheet(wb, "Septembre 2026", dt.date(2026, 8, 31), "0F766E")
build_sheet(wb, "Octobre 2026", dt.date(2026, 9, 28), "B45309")
out = "planning_nouvelle_DA.xlsx"
wb.save(out)
print("écrit :", out)
