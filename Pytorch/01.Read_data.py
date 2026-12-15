
from torch.utils.data import Dataset
from PIL import Image
import os

'''
torch is an open-source machine learning library. It provides a flexible and efficient platform for building and training deep learning models.

torch.utils.data provides utilities for handling and loading datasets, including the Dataset and DataLoader classes.

Dataset is an abstract class representing a dataset. Your custom dataset should inherit Dataset and override the following methods:
    __len__ so that len(dataset) returns the size of the dataset.
    __getitem__ to support the indexing such that dataset[i] can be used to get the i-th sample.

    Optionally, you can also override the __init__ method to initialize your dataset with any required parameters.
    
    This allows you to define how your dataset is structured and how to access its elements.

PIL (Python Imaging Library) is a library that provides image processing capabilities in Python. It allows you to open, manipulate, and save various image file formats.

Image is a module within PIL that provides the core functionality for opening, manipulating, and saving images.

os is a module that provides a way of using operating system dependent functionality like reading or writing to the file system.
'''



class MyDataset(Dataset):
    # 初始化数据集，设置根目录和标签目录
    def __init__(self, root_dir, subclass_dir):
        self.root_dir = root_dir
        self.subclass_dir = subclass_dir

        self.path = os.path.join(self.root_dir, self.subclass_dir)
        self.img_path = os.listdir(self.path)

    # 获取指定索引的图片
    def __getitem__(self, index):
        img_name = self.img_path[index]
        img_item_path = os.path.join(self.path, img_name)

        img = Image.open(img_item_path)
        return img
    
    # 返回数据集的长度
    def __len__(self):
        return len(self.img_path)

if __name__ == "__main__":
    # 1. 设置路径 (根据你左侧的目录结构)
    # 注意：这里的路径是相对你当前工作区(Daily_Learning)的路径，如果终端报错找不到路径，请使用绝对路径
    root_dir = "Pytorch/dataset_training/data/train"

    ants_dir = "ants"
    bees_dir = "bees"
    
    # 2. 实例化数据集
    ants_dataset = MyDataset(root_dir, ants_dir)
    bees_dataset = MyDataset(root_dir, bees_dir)

    train_dataset = ants_dataset + bees_dataset
    print(f"训练集共有 {len(train_dataset)} 张图片")
    
    print(f"文件夹里共有 {len(ants_dataset)} 张图片")
    print(f"读取到的前 5 个文件名: {ants_dataset.img_path[:5]}")

    print(f"文件夹里共有 {len(bees_dataset)} 张图片")
    print(f"读取到的前 5 个文件名: {bees_dataset.img_path[:5]}")
    
    # 3. 尝试读取第一张图片 (索引为 0)
    img = ants_dataset[0]
    
    # 4. 验证结果
    # PIL 读取后的对象是一个 Image 对象，可以打印它的尺寸和格式
    print(f"成功读取第一张图片！尺寸: {img.size}, 格式: {img.format}")
    
    # 5. 显示图片（会弹出一个系统默认的图片查看器）
    img.show()