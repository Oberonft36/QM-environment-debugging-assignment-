# 深度学习环境排障与复现项目

## 一、项目简介

本项目旨在通过分析一个存在依赖冲突的 Python 深度学习环境，完成以下目标：

- 复现安装失败过程

- 定位至少 4 处冲突问题

- 提出“最小修复方案”和“工程修复方案”

- 构建可复现环境

  

## 二、实验环境

- 操作系统：Windows 
- Conda 版本：`conda 25.11.0`
- Python 版本：3.11（初始环境）
- GPU：有 
- CUDA：可用 
- 命令行程序：cmd



## 三、问题复现

### 1. 创建环境

```bash
conda create -n lhz python=3.11 -y
conda activate lhz
```

### 2. 安装故障并写入logs

```bash
pip install -r requirements_test.txt > logs/install_failed.log 2>&1
```

### 3. 结果

安装失败（详见 `logs/install_failed.log`）



## 四、冲突概述

在安装过程中发现以下主要问题：

1. Python 版本与部分库（如 numba、tensorflow）不兼容
2. torch 与 torchvision 版本不匹配
3. sklearn==0.0 包名问题
4. pip 与 conda 混用

详细分析见 `conflict_analysis.md`



## 五、最小修复方案（lhz-mini）

尽量少改动原始 `requirements_broken.txt`，让环境能装上并跑通

### 1. 创建环境

```bash
conda create -n lhz-mini python=3.10 -y
conda activate lhz-mini
```

### 2. 安装修复后的依赖

```bash
pip install -r requirements_fixed.txt
```

### 3. 验证环境

```bash
python check_env.py
```



## 六、工程修复方案（lhz-project）

面向后续 YOLO / PyTorch 项目训练，得到一个更合理、更稳定的环境方案

### 1. 创建环境和安装依赖

```bash
conda env create -f environment_fixed.yml
pip install -r requirements_fixed.txt
conda activate lhz-project
```

### 2. 验证环境

```bash
python check_env.py
```



## 七、check_env.py 说明

运行：

```bash
python check_env.py
```

输出内容包括：

- Python 版本
- Conda 环境名称
- torch / torchvision 版本
- CUDA 是否可用
- GPU 名称或 CPU only
- 关键库导入测试（numpy / pandas / cv2 / matplotlib）



## 八、项目结构

```
.
│  check_env.py
│  conflict_analysis.md
│  environment_fixed.yml
│  fix_strategy.md
│  README.md
│  requirements_broken.txt
│  requirements_fixed.txt
│  requirements_test1.txt
│  requirements_test2.txt
│  requirements_test3.txt
│  requirements_test4.txt
│
├─logs
│      install_failed_1.log
│      install_failed_2.log
│      install_failed_3.log
│      install_failed_4.log
│      install_failed_5.log
│
└─photo
        `install_failed_1.log`.png
        `install_failed_2.log`.png
```



## 九、复现说明

只需执行以下步骤即可复现最终环境：

```bash
conda env create -f environment_fixed.yml
pip install -r requirements_fixed.txt
conda activate lhz-project
python check_env.py
```



## 十、常见问题

### 1. 为什么显示 CPU only？

可能原因：

- 未安装 CUDA 版本 PyTorch
- 当前环境为 CPU-only 版本

### 2. 为什么不能用 sklearn==0.0？

因为该包只是占位符，应使用 `scikit-learn`

### 3. 为什么 torch 和 torchvision 不能随意搭配？

两者版本必须严格对应，否则会出现不兼容或报错



## 十一、总结

本项目通过完整的排障流程，实现了：

- 环境构建
- 增强对不同类型冲突的理解
- 可复现环境的工程管理