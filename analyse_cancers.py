import pandas as pd
import matplotlib.pyplot as plt

file_path = 'tsolides-i-tousages.csv'
data = pd.read_csv(file_path, encoding='latin1', sep=';')

evolution_sexe = data.groupby(['ANNEE', 'SEXE'])['CAS_PRED'].sum().reset_index()

top_cancers_hommes = (
    data[data['SEXE'] == 1]
    .groupby('SITE')['CAS_PRED']
    .sum()
    .nlargest(5)
)

top_cancers_femmes = (
    data[data['SEXE'] == 2]
    .groupby('SITE')['CAS_PRED']
    .sum()
    .nlargest(5)
)

plt.figure(figsize=(12, 6))
for sexe in evolution_sexe['SEXE'].unique():
    subset = evolution_sexe[evolution_sexe['SEXE'] == sexe]
    label = 'Hommes' if sexe == 1 else 'Femmes'
    plt.plot(subset['ANNEE'], subset['CAS_PRED'], label=label, marker='o')

plt.title("Évolution de l'incidence des cancers en France (1990–2023)")
plt.xlabel('Année')
plt.ylabel('Nombre de cas prédits')
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()

fig, axes = plt.subplots(1, 2, figsize=(14, 6))

top_cancers_hommes.plot(kind='bar', ax=axes[0], color='skyblue')
axes[0].set_title('Top 5 cancers - Hommes')
axes[0].set_ylabel('Nombre de cas')
axes[0].tick_params(axis='x', rotation=45)

top_cancers_femmes.plot(kind='bar', ax=axes[1], color='pink')
axes[1].set_title('Top 5 cancers - Femmes')
axes[1].set_ylabel('Nombre de cas')
axes[1].tick_params(axis='x', rotation=45)

plt.tight_layout()
plt.show()
