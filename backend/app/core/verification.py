import random
import string
import time
from typing import Dict, Optional

# 内存存储验证码，生产环境中应使用数据库或Redis
verification_codes: Dict[str, Dict] = {}

# 验证码有效期（分钟）
VERIFICATION_CODE_EXPIRY = 5

# 生成随机验证码
def generate_verification_code(length: int = 6) -> str:
    return ''.join(random.choices(string.digits, k=length))

# 保存验证码
def save_verification_code(email: str, code: str) -> None:
    expiry_time = time.time() + (VERIFICATION_CODE_EXPIRY * 60)
    verification_codes[email] = {
        'code': code,
        'expiry_time': expiry_time
    }

# 验证验证码
def verify_verification_code(email: str, code: str) -> bool:
    if email not in verification_codes:
        return False
    
    code_data = verification_codes[email]
    if code_data['code'] != code:
        return False
    
    if time.time() > code_data['expiry_time']:
        # 验证码已过期，删除
        del verification_codes[email]
        return False
    
    return True

# 删除验证码
def delete_verification_code(email: str) -> None:
    if email in verification_codes:
        del verification_codes[email]