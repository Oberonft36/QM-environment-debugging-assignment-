# conflict_analysis

## 1. 复现方式

我采用了“逐步移除+继续复现”的方法，分别得到 5 份日志：`install_failed_1.log` 到 `install_failed_5.log`。前 4 份日志暴露了不同的冲突，第 5 份日志用于验证

**复现命令：**

```bash
pip install -r requirements_broken.txt > logs/install_failed.log 2>&1
```

------

## 2. 问题一：将 `python==3.11` 写入 requirements 文件

**问题类型：包名问题**

### 现象

`install_failed_1.log` 报错：

```text
ERROR: Could not find a version that satisfies the requirement python==3.11
```

![](photo\`install_failed_1.log`.png)

### 根因解释

`requirements.txt` 是给 `pip` 安装Python包用的，不是用来安装Python解释器的。
当 `pip` 读到 `python==3.11` 时，会尝试把 python当成一个普通 PyPI 包名去查找，因此报错。

### Conda 与 pip 差异

Conda 负责环境与解释器版本；

pip 负责在现有解释器中安装 Python 包。

------

## 3. 问题二：`numba==0.56.4` 与 Python 3.11 不兼容

**问题类型：Python 版本问题**

### 现象

在移除 `python==3.11` 后，`install_failed_2.log` 报出：

```text
RuntimeError: Cannot install on Python version 3.11.15; only versions >=3.7,<3.11 are supported.
ERROR: Failed to build 'numba' when getting requirements to build wheel
```

![](photo\`install_failed_2.log`.png)

### 根因解释

`numba==0.56.4` 仅支持 `>=3.7,<3.11`，而当前环境是 `Python 3.11.15`。

原始`requirements_fixed`要求了 `Python 3.11` 版本和一个不支持该 Python 版本的 numba 版本。



------

## 4. 问题三：`tensorflow==2.10.0` 在当前环境中无可用发行版

**问题类型：Python 版本问题**

### 现象

在继续移除 `numba` 后，`install_failed_3.log` 报出：

```text
ERROR: Could not find a version that satisfies the requirement tensorflow==2.10.0
ERROR: No matching distribution found for tensorflow==2.10.0
```

### 根因解释

在当前的 `Python 3.11` 环境下，`tensorflow==2.10.0` 版本没有可安装的包。

------

## 5. 问题四：`torch==2.2.0` 与 `torchvision==0.10.0` 的组合不合理

**问题类型：包间依赖问题**

### 现象

在继续移除 `tensorflow` 后，`install_failed_4.log` 报出：

```text
ERROR: Could not find a version that satisfies the requirement torchvision==0.10.0
ERROR: No matching distribution found for torchvision==0.10.0
```

### 根因解释

 `torch==2.2.0`，`torchvision==0.10.0`因此同时存在“当前环境下不可安装”和“版本不协调”两个问题。

## 6. Conda 与 pip 的解析差异

Conda 管理Python 解释器版本并进行环境隔离。

pip 在确定的解释器中安装 Python 包，不会更改 Python 版本，所以`python==3.11` 写进 requirements 会直接失败，且一旦某个包不支持当前 Python，pip 就会中断并报错。

## 7. 结论

### 包名问题

`python==3.11`：把解释器写入 requirements。

### Python 版本问题

`numba==0.56.4` 不支持 Python 3.11。

`tensorflow==2.10.0` 在当前 Python 3.11 环境中无匹配版本。

### 包间依赖问题

`torch==2.2.0` 与 `torchvision==0.10.0` 的搭配不合理，导致 `torchvision` 无法解析安装。