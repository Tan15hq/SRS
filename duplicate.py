import os
import shutil
import random

# Path to the dataset root containing word folders
root_dir = 'C:/Users/Tanishq/OneDrive/Desktop/srs_data_gestures/datasetwithpose250'
original_start = 30
original_end = 229
target_end = 529

original_indices = list(range(original_start, original_end + 1))  # [30, 31, ..., 229]
total_duplicates_needed = (target_end - original_end)  # 300

# Build duplication plan: 100 folders duplicated twice, 100 folders duplicated once
duplication_plan = original_indices.copy()
duplication_plan += random.sample(original_indices, total_duplicates_needed - len(duplication_plan))  # Now 300 entries

# Shuffle for randomness
random.shuffle(duplication_plan)

for word in os.listdir(root_dir):
    word_path = os.path.join(root_dir, word)
    if not os.path.isdir(word_path):
        continue

    print(f"Processing word: {word}")

    # Determine next folder name starting from 230
    next_index = original_end + 1

    for source_index in duplication_plan:
        src_folder = os.path.join(word_path, str(source_index))
        dst_folder = os.path.join(word_path, str(next_index))

        # Copy folder with content
        shutil.copytree(src_folder, dst_folder)
        next_index += 1

print("✅ Duplication completed with normalization.")