from classifier import classifier

def classify_images(images_dir, results_dic, model):
    for filename, value in results_dic.items():
        true_label = value[0]
        pred = classifier(images_dir + filename, model)
        pred = pred.lower().strip()
        results_dic[filename].append(pred)

        # Determine match (exact label match present in classifier string)
        # Classifier can return comma-separated list of synsets; check substring match
        match = 1 if true_label in [p.strip() for p in pred.split(',')] else 0
        results_dic[filename].append(match)
    return results_dic
