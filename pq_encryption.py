import random
import hashlib

# ===================== 全局参数 =====================
N = 256
Q = 8192
HALF_Q = Q // 2

# 生成小噪声 [-2,2]
def sample_noise():
    return random.randint(-2, 2)

# 多项式模环乘法 x^N+1 循环卷积（不用模Q）
def poly_mul(a, b):
    res = [0]*N
    for i in range(N):
        if a[i] == 0:
            continue
        for j in range(N):
            pos = (i + j) % N
            sign = 1 if (i+j) < N else -1
            res[pos] = res[pos] + sign * a[i] * b[j]
    return res

# 多项式加法（不用模Q）
def poly_add(a, b):
    return [x+y for x,y in zip(a,b)]

# 多项式减法（不用模Q）
def poly_sub(a, b):
    return [x-y for x,y in zip(a,b)]

# ===================== 密钥生成 =====================
def key_gen():
    sk = [sample_noise() for _ in range(N)]
    a = [random.randint(0, Q-1) for _ in range(N)]
    e = [sample_noise() for _ in range(N)]
    as_s = poly_mul(a, sk)
    b = poly_add(as_s, e)
    pk = (a, b)
    return pk, sk

# ===================== 加解密 =====================
def encrypt(pk, msg_bit):
    a, b = pk
    r = [sample_noise() for _ in range(N)]
    e1 = [sample_noise() for _ in range(N)]
    e2 = [sample_noise() for _ in range(N)]

    c1 = poly_add(poly_mul(a, r), e1)
    # 编码消息：0加0，1加HALF_Q
    m_poly = [HALF_Q * msg_bit for _ in range(N)]
    br = poly_mul(b, r)
    c2 = poly_add(poly_add(br, e2), m_poly)
    return (c1, c2)

def decrypt(sk, cipher):
    c1, c2 = cipher
    s_c1 = poly_mul(c1, sk)
    v = poly_sub(c2, s_c1)
    avg = sum(v) / N
    # 对于msg=0，avg≈噪声；msg=1，avg≈HALF_Q+噪声
    return 1 if avg > HALF_Q / 2 else 0

# ===================== 字符串加解密扩展 =====================
def string_to_bits(s):
    """将字符串转换为比特列表"""
    bits = []
    for char in s:
        # 获取字符的UTF-8编码
        utf8_bytes = char.encode('utf-8')
        for byte in utf8_bytes:
            # 将每个字节转换为8位二进制
            for i in range(7, -1, -1):
                bits.append((byte >> i) & 1)
    return bits

def bits_to_string(bits):
    """将比特列表转换回字符串"""
    bytes_list = []
    for i in range(0, len(bits), 8):
        if i + 8 <= len(bits):
            byte = 0
            for j in range(8):
                byte = (byte << 1) | bits[i + j]
            bytes_list.append(byte)
    try:
        return bytes(bytes_list).decode('utf-8')
    except:
        return ""

def encrypt_string(pk, plaintext):
    """加密字符串"""
    bits = string_to_bits(plaintext)
    cipher_list = []
    for bit in bits:
        cipher = encrypt(pk, bit)
        cipher_list.append(cipher)
    return cipher_list

def decrypt_string(sk, cipher_list):
    """解密字符串"""
    bits = []
    for cipher in cipher_list:
        bit = decrypt(sk, cipher)
        bits.append(bit)
    return bits_to_string(bits)

# ===================== 简易签名验签 =====================
def get_hash(msg):
    return hashlib.sha256(msg.encode()).digest()

def sign(sk, msg):
    h = get_hash(msg)
    seed = int.from_bytes(h, byteorder="big") % Q
    random.seed(seed)
    sig = [(x * seed) % Q for x in sk]
    return sig

def verify(pk, sk, msg, sig):
    h = get_hash(msg)
    seed = int.from_bytes(h, byteorder="big") % Q
    random.seed(seed)
    std_sig = [(x * seed) % Q for x in sk]
    return std_sig == sig

# ===================== 测试运行 =====================
if __name__ == "__main__":
    # 1. 生成密钥
    pub_key, pri_key = key_gen()
    print("密钥生成完成")

    # 2. 加解密测试（测试0和1）
    print("\n--- 单比特加解密测试 ---")
    for plain in [0, 1]:
        cipher_text = encrypt(pub_key, plain)
        dec_plain = decrypt(pri_key, cipher_text)
        if dec_plain == plain:
            print(f"原始比特:{plain} 解密结果:{dec_plain} [OK]")
        else:
            print(f"原始比特:{plain} 解密结果:{dec_plain} [FAIL]")

    # 3. 字符串加密测试
    print("\n--- 字符串加密测试 ---")
    test_strings = ["Hello", "你好", "后量子加密算法", "Quantum-safe Cryptography"]
    for test_str in test_strings:
        cipher = encrypt_string(pub_key, test_str)
        decrypted_str = decrypt_string(pri_key, cipher)
        if decrypted_str == test_str:
            print(f"原始: '{test_str}' -> 解密: '{decrypted_str}' [OK]")
        else:
            print(f"原始: '{test_str}' -> 解密: '{decrypted_str}' [FAIL]")

    # 4. 签名验签测试
    print("\n--- 签名验签测试 ---")
    test_msg = "后量子加密算法测试"
    sign_data = sign(pri_key, test_msg)
    is_ok = verify(pub_key, pri_key, test_msg, sign_data)
    if is_ok:
        print(f"签名校验结果: {is_ok} [OK]")
    else:
        print(f"签名校验结果: {is_ok} [FAIL]")

    # 5. 测试被篡改的签名
    print("\n--- 篡改签名测试 ---")
    tampered_msg = "被篡改的消息"
    tampered_ok = verify(pub_key, pri_key, tampered_msg, sign_data)
    if not tampered_ok:
        print(f"篡改消息后签名校验: {tampered_ok} [OK]")
    else:
        print(f"篡改消息后签名校验: {tampered_ok} [FAIL]")
