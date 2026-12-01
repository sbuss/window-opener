"""Validate the signed image with the same RSA-PSS/SHA256 public key as M6."""
from pathlib import Path
import re
from cryptography.hazmat.primitives import hashes,serialization
from cryptography.hazmat.primitives.asymmetric import padding

def verify_image(image,header):
 data=Path(image).read_bytes()
 if len(data)<513:raise ValueError('Image is too short')
 pem=re.search(rb'-----BEGIN PUBLIC KEY-----.*?-----END PUBLIC KEY-----',Path(header).read_bytes(),re.S)
 if not pem:raise ValueError('No embedded public key')
 key=serialization.load_pem_public_key(pem[0]+b'\n')
 length=(key.key_size+7)//8
 if any(data[-512+length:]):raise ValueError('Noncanonical signature padding')
 key.verify(data[-512:-512+length],data[:-512],padding.PSS(mgf=padding.MGF1(hashes.SHA256()),salt_length=padding.PSS.MAX_LENGTH),hashes.SHA256())
 return data[:-512]
