# 后量子加密算法实现

基于学习目的实现的后量子加密算法，包含密钥生成、加解密和签名验签功能。

[🇨🇳 中文](README_zh.md) | [🇺🇸 English](README.md)

---

## 功能特性

- **密钥生成** - 生成公钥和私钥对
- **单比特加解密** - 支持单个比特的加密和解密
- **字符串加解密** - 支持完整字符串的加密和解密
- **签名验签** - 支持消息签名和验证

## 技术实现

### 算法参数
- N = 256 - 多项式维度
- Q = 8192 - 模数
- HALF_Q = Q // 2 - 用于消息编码

### 核心组件
1. **噪声生成** - 生成 [-2, 2] 范围内的小噪声
2. **多项式乘法** - 基于 x^N+1 循环卷积的多项式乘法
3. **多项式加法/减法** - 逐元素运算

### 加密原理
- 消息编码：0 → 0, 1 → HALF_Q
- 解密通过计算平均值判断原始比特
- 支持 UTF-8 字符串加密

## 使用方法

### 1. 生成密钥

```python
from pq_encryption import key_gen

pub_key, pri_key = key_gen()
```

### 2. 单比特加解密

```python
from pq_encryption import encrypt, decrypt

# 加密
cipher = encrypt(pub_key, 1)

# 解密
bit = decrypt(pri_key, cipher)
```

### 3. 字符串加解密

```python
from pq_encryption import encrypt_string, decrypt_string

# 加密字符串
message = "Hello World"
cipher = encrypt_string(pub_key, message)

# 解密字符串
decrypted = decrypt_string(pri_key, cipher)
```

### 4. 签名验签

```python
from pq_encryption import sign, verify

# 签名
signature = sign(pri_key, "消息内容")

# 验证
is_valid = verify(pub_key, pri_key, "消息内容", signature)
```

## 测试运行

```bash
python pq_encryption.py
```

运行结果示例：

```
密钥生成完成

--- 单比特加解密测试 ---
原始比特:0 解密结果:0 [OK]
原始比特:1 解密结果:1 [OK]

--- 字符串加密测试 ---
原始: 'Hello' -> 解密: 'Hello' [OK]
原始: '你好' -> 解密: '你好' [OK]
原始: '后量子加密算法' -> 解密: '后量子加密算法' [OK]
原始: 'Quantum-safe Cryptography' -> 解密: 'Quantum-safe Cryptography' [OK]

--- 签名验签测试 ---
签名校验结果: True [OK]

--- 篡改签名测试 ---
篡改消息后签名校验: False [OK]
```

## 项目结构

```
├── pq_encryption.py    # 主算法实现
├── README.md          # 英文说明文档
└── README_zh.md       # 中文说明文档
```

## 依赖要求

- Python 3.x
- 无需额外依赖（仅使用标准库 random、hashlib）

## ⚠️ 注意事项

本实现仅用于**学习和研究目的**，不建议用于生产环境。真实的后量子加密算法需要经过严格的安全性分析和标准化流程。

## 参考资料

- CRYSTALS-Kyber 后量子密钥封装机制
- NIST 后量子密码标准化项目
