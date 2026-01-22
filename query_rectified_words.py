import pandas as pd
from pyllicagram import pyllicagram
import time
from urllib.error import URLError

# Read the CSV file
reforme_data = pd.read_csv("reforme_ortho_clean_full.csv")

# Extract all rectified words (remove duplicates and NaN values)
rectified_words = reforme_data["rectified"].dropna().unique().tolist()

print(f"Analyse de {len(rectified_words)} mots rectifiés...")
print("Requête individuelle de chaque mot pour obtenir les fréquences exactes...\n")

# Query each word individually to get accurate frequencies
MAX_RETRIES = 3
RETRY_DELAY = 2  # seconds

word_frequencies_dict = {}
failed_words = []

def query_word(word, word_num, total_words):
    """Query a single word with retry logic"""
    for attempt in range(MAX_RETRIES):
        try:
            result = pyllicagram(
                [word],  # Query one word at a time
                corpus="lemonde",
                debut=1989,
                fin=2023,
                resolution="annee",
                somme=True
            )
            
            # Sum ratios across all years for this word
            if 'ratio' in result.columns:
                total_freq = result['ratio'].sum()
                word_frequencies_dict[word] = total_freq
                print(f"[{word_num}/{total_words}] {word:30s} → {total_freq:12.6f}")
                return True
            else:
                print(f"[{word_num}/{total_words}] {word:30s} → ✗ (pas de colonne 'ratio')")
                return False
                
        except (URLError, TimeoutError) as e:
            if attempt < MAX_RETRIES - 1:
                time.sleep(RETRY_DELAY * (attempt + 1))  # Exponential backoff
            else:
                print(f"[{word_num}/{total_words}] {word:30s} → ✗ (timeout après {MAX_RETRIES} tentatives)")
                failed_words.append(word)
                return False
        except Exception as e:
            print(f"[{word_num}/{total_words}] {word:30s} → ✗ (erreur: {str(e)[:50]})")
            if attempt == MAX_RETRIES - 1:
                failed_words.append(word)
            return False
    return False

# Query each word individually
total_words = len(rectified_words)
for i, word in enumerate(rectified_words, 1):
    query_word(word, i, total_words)
    # Small delay to avoid overwhelming the API
    if i % 10 == 0:
        time.sleep(0.5)

# Create DataFrame from results
if word_frequencies_dict:
    word_frequencies = pd.DataFrame([
        {'word': word, 'total_frequency': freq}
        for word, freq in word_frequencies_dict.items()
    ])
    word_frequencies = word_frequencies.sort_values('total_frequency', ascending=False)
    
    # Save to CSV
    word_frequencies.to_csv('rectified_words_by_frequency.csv', index=False)
    
    print(f"\n{'='*60}")
    print(f"{len(word_frequencies)} mots classés par fréquence")
    print(f"{'='*60}")
    print("\nTop 20 mots les plus fréquents:")
    print("-" * 60)
    print(f"{'Rang':<6} {'Mot':<30} {'Fréquence totale':<20}")
    print("-" * 60)
    for rank, (idx, row) in enumerate(word_frequencies.head(20).iterrows(), 1):
        print(f"{rank:<6} {row['word']:<30} {row['total_frequency']:<20.6f}")
    
    print(f"\n{'='*60}")
    print(f"Résultats sauvegardés dans 'rectified_words_by_frequency.csv'")
    
    if failed_words:
        print(f"\n⚠ {len(failed_words)} mots n'ont pas pu être traités:")
        for word in failed_words[:10]:  # Show first 10
            print(f"   - {word}")
        if len(failed_words) > 10:
            print(f"   ... et {len(failed_words) - 10} autres")
else:
    print("\n✗ Aucun résultat obtenu. Vérifiez votre connexion internet.")
