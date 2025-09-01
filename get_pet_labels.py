import os

def get_pet_labels(image_dir):
    results_dic = {}
    filenames = [f for f in os.listdir(image_dir) if f.lower().endswith(('.jpg', '.jpeg', '.png'))]
    for fname in filenames:
        # Skip hidden/system files
        if fname.startswith('.'):
            continue
        # Build label from filename, ignoring non-letters and numeric id parts
        core = os.path.splitext(fname)[0]
        words = [w for w in core.lower().split('_') if w.isalpha()]
        label = ' '.join(words).strip()
        if fname in results_dic:
            print(f'** Warning: Duplicate file found: {fname}')
        results_dic[fname] = [label]
    return results_dic

if __name__ == '__main__':
    d = get_pet_labels('pet_images/')
    print('Sample of labels:', list(d.items())[:5])
