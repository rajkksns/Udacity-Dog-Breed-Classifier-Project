#!/usr/bin/env bash
set -e
python check_images.py --arch alexnet --dir pet_images/ --dogfile dognames.txt
python check_images.py --arch vgg --dir pet_images/ --dogfile dognames.txt
python check_images.py --arch resnet --dir pet_images/ --dogfile dognames.txt
