"""Local Windows credential or portable environment configuration."""
import os
from pathlib import Path
import ctypes

def google_api_key():
    encrypted = Path(__file__).resolve().parents[1] / '.secrets' / 'google_api_key.dpapi'
    if os.name == 'nt' and encrypted.exists():
        class Blob(ctypes.Structure):
            _fields_ = [('size', ctypes.c_uint32), ('data', ctypes.POINTER(ctypes.c_ubyte))]
        raw = bytes.fromhex(encrypted.read_text(encoding='ascii').strip())
        buffer = (ctypes.c_ubyte * len(raw)).from_buffer_copy(raw)
        source, target = Blob(len(raw), buffer), Blob()
        crypt = ctypes.WinDLL('crypt32', use_last_error=True)
        if not crypt.CryptUnprotectData(ctypes.byref(source), None, None, None, None, 1, ctypes.byref(target)):
            raise RuntimeError('Unable to unlock local Google credential')
        try:
            return ctypes.string_at(target.data, target.size).decode('utf-16-le')
        finally:
            ctypes.memset(target.data, 0, target.size)
            kernel = ctypes.WinDLL('kernel32')
            kernel.LocalFree.argtypes = [ctypes.c_void_p]
            kernel.LocalFree(target.data)
    key = os.environ.get('GOOGLE_API_KEY') or os.environ.get('GEMINI_API_KEY')
    if not key:
        raise RuntimeError('Set GOOGLE_API_KEY or GEMINI_API_KEY')
    return key
