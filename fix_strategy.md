# 最小修复

## 最小修复的修改及理由

 只修改`requirements_fixed.txt` ，改为：

```
scikit-learn==1.3.2
numpy==1.26.4
numba==0.56.4
pandas==2.2.2
tensorflow==2.10.0
torch==2.2.0
torchvision==0.17.0
opencv-python==4.5.5.64
matplotlib==3.8.4
jupyter==1.0.0
```

### 修改一，删掉 `python==3.11`，将python版本设为3.10

`requirements.txt` 是 pip 的包清单，不是 Python 解释器管理文件，解释器版本给 Conda：

```
conda create -n lhz-mini python=3.10
```

将`python=3.10`免去了删除`numba`。

### 修改二：`sklearn==0.0` 改成 `scikit-learn==1.3.2`

`scikit-learn`是机器学习的包名

### 修改三：`torchvision==0.10.0` 改成 `torchvision==0.17.0`

`torch` 和 `torchvision` 不能混用，需要搭配。 `torch==2.2.0` 被搭配了一个过旧的 `torchvision==0.10.0`。



## 最小修复复现

### 1. 建最小修复的环境

```
conda create -n lhz-mini python=3.10 -y
```

### 2. 激活环境

```
conda activate lhz-mini
```

### 3. 安装修复后的 requirements

```
pip install -r requirements_fixed.txt
```

### 4.运行验证

```
python check_env.py
```



## 最小修复里 Conda 和 pip 分工

Conda 负责创建隔离环境及指定 Python 版本（3.10），pip 负责根据 `requirements_fixed.txt` 安装 Python 包。详细分工见下文Conda和pip分工。





# 工程修复

## 工程修复的修改及理由

新增`environment_fixed.yml` ：

```yaml
name: lhz-project
channels:
  - pytorch
  - nvidia
dependencies:
  - python=3.11
  - pip
  - numpy=1.26.4
  - pandas=2.2.2
  - matplotlib=3.8.4
  - pytorch=2.2.0
  - torchvision=0.17.0
  - pytorch-cuda=11.8
  - pip:
      - opencv-python==4.8.1.78
      - scikit-learn==1.4.2
```

`requirements_fixed.txt` 改为：

```txt
opencv-python==4.8.1.78
scikit-learn==1.4.2
```

### 修改一：把 `requirements_fixed.txt`的部分包放入`environment_fixed.yml`中

不再把所有包都交给 pip。Conda 负责基础环境和大包，pip 负责适合 PyPI 安装的包，更规范。

### 修改二：删除 `numba==0.56.4`

工程修复中删除`numba==0.56.4`，numba被用于加快数值计算速度，它不是 YOLO / PyTorch 的核心依赖

### 修改三：删除 `tensorflow==2.10.0`

pytorch比tensorflow在对yolo生态更适配

### 修改四：`sklearn==0.0` 改成 `scikit-learn==1.4.2`

原因与最小修复相同。

### 修改五：保留 `torch==2.2.0`，将 `torchvision==0.10.0` 改成 `torchvision==0.17.0`

将torchvision版本换为适配于当前环境的版本

### 修改六：`opencv-python==4.5.5.64` 改成 `opencv-python==4.8.1.78`

OpenCV 在图像任务中常用，选择较新的稳定版本更有利于后续训练

### 修改七：加入 `pytorch-cuda=11.8`

工程修复中增加`pytorch-cuda=11.8`，如果机器有 GPU，则显式选择 CUDA 版本。



## 工程修复复现

### 1. 建工程修复环境

```bash
conda env create -f environment_fixed.yml
```

------

### 2. 激活环境

```bash
conda activate lhz-project
```

------

### 3. 如需单独补装 pip 包

```bash
pip install -r requirements_fixed.txt
```

### 4.运行验证

```
python check_env.py
```



# Conda 和 pip 分工

### Conda 负责

Python 解释器，numpy，pandas，matplotlib，pytorch，torchvision，pytorch-cuda

### pip 负责

opencv-python，scikit-learn



# 为什么不能随意混用不匹配的 `torch / torchvision`

若torch版本和torchvision包混用，容易出现无法安装，导入失败，运行时报兼容错误



# 如果有 GPU，如何选择 CUDA 版本；如果没有 GPU，如何选择 CPU 版本

### 有 GPU

根据：显卡型号、NVIDIA 驱动版本、PyTorch 官方文档选择对应的 `pytorch-cuda` 版本，尽量用CUDA。

### 没有 GPU

在`environment_fixed.yml` 中新增`-cpuonly`。



# 避免同类问题的原则

### 1. 不把 Python 解释器版本写进requirements

解释器版本应由 conda 环境管理。

### 2. 深度学习包必须选择兼容组合

### 3. 基础环境优先交给 conda

例如 Python、numpy、pandas、matplotlib、PyTorch。

### 4. 适合 PyPI 的包交给 pip 