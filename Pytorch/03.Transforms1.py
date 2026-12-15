from torchvision import transforms
from PIL import Image
from torch.utils.tensorboard import SummaryWriter

'''
torchvision is a library that provides popular datasets, model architectures, and common image transformations for computer vision tasks.

transforms module provides common image transformations such as resizing, cropping, normalization, and conversion to tensor.
'''


img_path = "E:\\Code\\Daily_Learning\\Pytorch\\dataset_training\\data\\train\\ants\\0013035.jpg"
img = Image.open(img_path)

tensor_trans = transforms.ToTensor()
img_tensor = tensor_trans(img)
# img_tensor = transforms.ToTensor()(img)

writer = SummaryWriter("logs")
writer.add_image("Tensor_img", img_tensor)
writer.close()

