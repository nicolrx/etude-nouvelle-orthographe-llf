import pandas as pd
import numpy as np
from pyllicagram import pyllicagram
import matplotlib.pyplot as plt
import time
from urllib.error import URLError

# Read the CSV file with traditional and rectified spellings
reforme_data = pd.read_csv("reforme_ortho_clean_full.csv")

# Extract all words from both columns
traditional_words = reforme_data["traditional"].dropna().values
rectified_words = reforme_data["rectified"].dropna().values

# Process words in batches to avoid timeouts
BATCH_SIZE = 100  # Process 100 words at a time
MAX_RETRIES = 3
RETRY_DELAY = 5  # seconds

def query_batch(words_batch, label, max_retries=MAX_RETRIES):
    """Query a batch of words with retry logic"""
    for attempt in range(max_retries):
        try:
            result = pyllicagram(
                list(words_batch),
                corpus="lemonde",
                debut=1979,
                fin=2023,
                resolution="annee",
                somme=True
            )
            return result
        except (URLError, TimeoutError) as e:
            if attempt < max_retries - 1:
                print(f"  Timeout pour {label}, nouvelle tentative dans {RETRY_DELAY}s...")
                time.sleep(RETRY_DELAY * (attempt + 1))
            else:
                print(f"  Échec après {max_retries} tentatives pour {label}")
                return None
        except Exception as e:
            print(f"  Erreur pour {label}: {e}")
            return None
    return None

# Get frequencies for traditional spelling
print("Traitement des mots traditionnels...")
all_traditional_results = []
total_batches_trad = (len(traditional_words) + BATCH_SIZE - 1) // BATCH_SIZE

for i in range(0, len(traditional_words), BATCH_SIZE):
    batch = traditional_words[i:i + BATCH_SIZE]
    batch_num = (i // BATCH_SIZE) + 1
    print(f"  Lot {batch_num}/{total_batches_trad} ({len(batch)} mots)...", end=" ", flush=True)
    
    result = query_batch(batch, f"traditionnel lot {batch_num}")
    if result is not None:
        all_traditional_results.append(result)
        print("✓")
    else:
        print("✗")
    
    time.sleep(0.5)  # Small delay between batches

# Combine traditional results
if all_traditional_results:
    print("Combinaison des résultats traditionnels...")
    combined_traditional = pd.concat(all_traditional_results, ignore_index=True)
    # Sum ratios by year
    frequences_traditional = combined_traditional.groupby('annee')['ratio'].sum().reset_index()
    frequences_traditional = frequences_traditional.sort_values('annee')
else:
    print("Erreur: aucun résultat pour les mots traditionnels")
    exit(1)

# Get frequencies for rectified spelling
print("\nTraitement des mots rectifiés...")
all_rectified_results = []
total_batches_rect = (len(rectified_words) + BATCH_SIZE - 1) // BATCH_SIZE

for i in range(0, len(rectified_words), BATCH_SIZE):
    batch = rectified_words[i:i + BATCH_SIZE]
    batch_num = (i // BATCH_SIZE) + 1
    print(f"  Lot {batch_num}/{total_batches_rect} ({len(batch)} mots)...", end=" ", flush=True)
    
    result = query_batch(batch, f"rectifié lot {batch_num}")
    if result is not None:
        all_rectified_results.append(result)
        print("✓")
    else:
        print("✗")
    
    time.sleep(0.5)  # Small delay between batches

# Combine rectified results
if all_rectified_results:
    print("Combinaison des résultats rectifiés...")
    combined_rectified = pd.concat(all_rectified_results, ignore_index=True)
    # Sum ratios by year
    frequences_rectified = combined_rectified.groupby('annee')['ratio'].sum().reset_index()
    frequences_rectified = frequences_rectified.sort_values('annee')
else:
    print("Erreur: aucun résultat pour les mots rectifiés")
    exit(1)

# Plot both lines on the same scale
fig, ax = plt.subplots()

ax.plot(frequences_traditional.annee, frequences_traditional.ratio, 
        color="black", label="Orthographe traditionnelle")
ax.plot(frequences_rectified.annee, frequences_rectified.ratio, 
        color="red", label="Orthographe réformée")

# Ensure both lines use the same y-axis scale
all_ratios = pd.concat([frequences_traditional.ratio, frequences_rectified.ratio])
y_min = all_ratios.min() * 0.95  # Add 5% padding below
y_max = all_ratios.max() * 1.05  # Add 5% padding above
ax.set_ylim(y_min, y_max)

ax.set_xlabel("Année")
ax.set_ylabel("Fréquence")
ax.legend()
plt.show()