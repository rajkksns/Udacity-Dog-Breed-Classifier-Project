def print_results(results_dic, results_stats, model, print_incorrect_dogs=False, print_incorrect_breed=False):
    print('\n*** Results Summary for Model:', model.upper(), '***')
    print('Total Images:', results_stats['n_images'])
    print('Dog Images:', results_stats['n_dogs_img'])
    print('Not-a-Dog Images:', results_stats['n_notdogs_img'])
    print('Pct Match: {:.2f}%'.format(results_stats['pct_match']))
    print('Pct Correct Dogs: {:.2f}%'.format(results_stats['pct_correct_dogs']))
    print('Pct Correct Breed: {:.2f}%'.format(results_stats['pct_correct_breed']))
    print('Pct Correct Not-Dogs: {:.2f}%'.format(results_stats['pct_correct_notdogs']))

    if print_incorrect_dogs:
        print('\nIncorrect Dog/Not-Dog Assignments:')
        for fname, v in results_dic.items():
            isdog_label, isdog_classifier = v[3], v[4]
            if isdog_label != isdog_classifier:
                print(f'  {fname}: label="{v[0]}", classifier="{v[1]}"')

    if print_incorrect_breed:
        print('\nIncorrect Breed (but correctly identified as dog):')
        for fname, v in results_dic.items():
            isdog_label, isdog_classifier, match = v[3], v[4], v[2]
            if isdog_label == 1 and isdog_classifier == 1 and match == 0:
                print(f'  {fname}: label="{v[0]}", classifier="{v[1]}"')
