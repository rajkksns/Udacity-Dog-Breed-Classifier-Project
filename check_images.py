from get_input_args import get_input_args
from get_pet_labels import get_pet_labels
from classify_images import classify_images
from adjust_results4_isadog import adjust_results4_isadog
from calculates_results_stats import calculates_results_stats
from print_results import print_results

import time

def main():
    start_time = time.time()

    in_arg = get_input_args()
    images_dir = in_arg.dir
    model = in_arg.arch
    dogfile = in_arg.dogfile

    # 1) Create labels dictionary
    results_dic = get_pet_labels(images_dir)

    # 2) Classify images
    classify_images(images_dir, results_dic, model)

    # 3) Adjust results for is-a-dog
    adjust_results4_isadog(results_dic, dogfile)

    # 4) Compute stats
    results_stats = calculates_results_stats(results_dic)

    # 5) Print results
    print_results(results_dic, results_stats, model, print_incorrect_dogs=True, print_incorrect_breed=True)

    # Timer
    end_time = time.time()
    tot_time = end_time - start_time
    hours = int(tot_time / 3600)
    minutes = int((tot_time % 3600) / 60)
    seconds = int((tot_time % 3600) % 60)
    print("\nTotal Elapsed Runtime: {}:{}:{}".format(hours, minutes, seconds))

if __name__ == '__main__':
    main()
