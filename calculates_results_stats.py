def calculates_results_stats(results_dic):
    stats = {
        'n_images': 0,
        'n_dogs_img': 0,
        'n_notdogs_img': 0,
        'n_match': 0,
        'n_correct_dogs': 0,
        'n_correct_notdogs': 0,
        'n_correct_breed': 0,
        'pct_match': 0.0,
        'pct_correct_dogs': 0.0,
        'pct_correct_breed': 0.0,
        'pct_correct_notdogs': 0.0
    }

    for fname, v in results_dic.items():
        # v = [label, classifier, match(0/1), isdog_label, isdog_classifier]
        stats['n_images'] += 1
        stats['n_match'] += int(v[2])
        isdog_label = int(v[3])
        isdog_classifier = int(v[4])

        if isdog_label == 1:
            stats['n_dogs_img'] += 1
            if isdog_classifier == 1:
                stats['n_correct_dogs'] += 1
            # correct breed only when it's a dog image and labels match
            if int(v[2]) == 1:
                stats['n_correct_breed'] += 1
        else:
            stats['n_notdogs_img'] += 1
            if isdog_classifier == 0:
                stats['n_correct_notdogs'] += 1

    if stats['n_images'] > 0:
        stats['pct_match'] = (stats['n_match'] / stats['n_images']) * 100.0
    if stats['n_dogs_img'] > 0:
        stats['pct_correct_dogs'] = (stats['n_correct_dogs'] / stats['n_dogs_img']) * 100.0
        stats['pct_correct_breed'] = (stats['n_correct_breed'] / stats['n_dogs_img']) * 100.0
    if stats['n_notdogs_img'] > 0:
        stats['pct_correct_notdogs'] = (stats['n_correct_notdogs'] / stats['n_notdogs_img']) * 100.0

    return stats
