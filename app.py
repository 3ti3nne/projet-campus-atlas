import plotly.express as px
import pandas as pd
from plotly.subplots import make_subplots
import plotly.graph_objects as go

données = pd.read_csv('https://docs.google.com/spreadsheets/d/e/2PACX-1vSC4KusfFzvOsr8WJRgozzsCxrELW4G4PopUkiDbvrrV2lg0S19-zeryp02MC9WYSVBuzGCUtn8ucZW/pub?output=csv')

données['chiffre_affaires'] = données['prix'] * données['qte']

par_produit = données.groupby('produit')

moyenne_ca_par_produit = par_produit['chiffre_affaires'].mean()
moyenne_volume_par_produit = par_produit['qte'].mean()

mediane_ca_par_produit = par_produit['chiffre_affaires'].median()
mediane_volume_par_produit = par_produit['qte'].median()

ecart_volume_vente_par_produit = par_produit['qte'].std()
variance_par_produit = par_produit['qte'].var()

print('moyenne ca')
print(moyenne_ca_par_produit)
print('moyenne volume')
print(moyenne_volume_par_produit)
print('mediane ca')
print(mediane_ca_par_produit)
print('mediane volume')
print(mediane_volume_par_produit)
print('ecart type volume')
print(ecart_volume_vente_par_produit)
print('variance volume')
print(variance_par_produit)

lignes = données.to_dict('records')

totaux = {}
for ligne in lignes:
    produit = ligne['produit']
    qte = ligne['qte']
    if produit in totaux:
        totaux[produit] += qte
    else:
        totaux[produit] = qte

plus_vendu = None
moins_vendu = None
max_qte = 0
min_qte = 999999

for produit in totaux:
    if totaux[produit] > max_qte:
        max_qte = totaux[produit]
        plus_vendu = produit
    if totaux[produit] < min_qte:
        min_qte = totaux[produit]
        moins_vendu = produit

print(f"plus vendu : {plus_vendu} ({max_qte} unités)")
print(f"moins vendu : {moins_vendu} ({min_qte} unités)")

ventes_par_produit = par_produit['qte'].sum().reset_index()
ca_par_produit = par_produit['chiffre_affaires'].sum().reset_index()
ventes_par_region = données.groupby('region')['qte'].sum().reset_index()

fig = make_subplots(rows=1, cols=3, specs=[[{'type':'pie'}, {'type':'pie'}, {'type':'pie'}]])

fig.add_trace(go.Pie(labels=ventes_par_region['region'], values=ventes_par_region['qte'], name='Par région'), row=1, col=1)
fig.add_trace(go.Pie(labels=ventes_par_produit['produit'], values=ventes_par_produit['qte'], name='Ventes par produit'), row=1, col=2)
fig.add_trace(go.Pie(labels=ca_par_produit['produit'], values=ca_par_produit['chiffre_affaires'], name='CA par produit'), row=1, col=3)

fig.update_layout(title_text='Analyse des ventes')
fig.write_html('dashboard.html')
print('dashboard.html généré avec succès !')