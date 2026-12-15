import os
import numpy as np
from PIL import Image
from torch.utils.tensorboard import SummaryWriter

'''
numpy is a library for numerical computing in Python. It provides support for arrays, matrices, and many mathematical functions to operate on these data structures.

tensorboard is a visualization tool for monitoring and debugging machine learning experiments. It allows you to visualize metrics, images, and other data during training.

SummaryWriter is a class provided by torch.utils.tensorboard that allows you to write data to TensorBoard logs. You can use it to log scalars, images, histograms, and more.

    Typically, tensorboard logs are stored in a directory, and you can launch TensorBoard to visualize these logs using the command: tensorboard --logdir=logs
'''



writer = SummaryWriter("logs")

image_path = "E:\\Code\\Daily_Learning\\Pytorch\\dataset_training\\data\\train\\ants\\0013035.jpg"
img_PIL = Image.open(image_path)
img_array = np.array(img_PIL)

writer.add_image("example_image", img_array, 1, dataformats="HWC")

# y = 2x
for i in range(100):
    # add scalar for y = 2x
    # add_scalar(tag, scalar_value, global_step)
    # scalar_value = y = 2i
    # global_step = x = i
    writer.add_scalar("y=2x", 2*i, i)

writer.close()