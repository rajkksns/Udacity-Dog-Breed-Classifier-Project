import argparse

def get_input_args():
    parser = argparse.ArgumentParser(description='Udacity Dog Breed Classifier')
    parser.add_argument('--dir', type=str, default='pet_images/', help='path to folder of images')
    parser.add_argument('--arch', type=str, default='vgg', help='CNN model architecture: vgg | alexnet | resnet')
    parser.add_argument('--dogfile', type=str, default='dognames.txt', help='file containing dog names')
    return parser.parse_args()

if __name__ == '__main__':
    args = get_input_args()
    print(args)
