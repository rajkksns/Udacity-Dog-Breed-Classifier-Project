def adjust_results4_isadog(results_dic, dogfile):
    # Read dog names into a set
    dognames = set()
    with open(dogfile, 'r') as f:
        for line in f:
            name = line.strip().lower()
            if name:
                dognames.add(name)

    for fname, value in results_dic.items():
        pet_label = value[0]
        classifier_label = value[1]
        # multi-label classifier outputs like 'maltese dog, maltese terrier'
        pred_names = [p.strip() for p in classifier_label.split(',')] if classifier_label else []

        isdog_pet = 1 if pet_label in dognames else 0
        isdog_classifier = 1 if any(p in dognames for p in pred_names) else 0

        value.extend([isdog_pet, isdog_classifier])
    return results_dic
