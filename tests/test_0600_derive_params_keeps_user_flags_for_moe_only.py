"""test_0600_derive_params_keeps_user_flags_for_moe_only — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import os
import sys
import struct

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def _gguf_str(text):
    b = text.encode()
    return struct.pack("<Q", len(b)) + b


def kv_str(key, val):
    return _gguf_str(key) + struct.pack("<I", 8) + _gguf_str(val)


def kv_u32(key, val):
    return _gguf_str(key) + struct.pack("<I", 4) + struct.pack("<I", val)


def _gguf(path, kvs, tensors=0, version=3):
    with open(path, "wb") as fh:
        fh.write(b"GGUF" + struct.pack("<I", version) + struct.pack("<Q", tensors) + struct.pack("<Q", len(kvs)))
        for kv in kvs:
            fh.write(kv)
        fh.write(b"\x00" * 256)


def _make_tree(tmp_path):
    moe_dir = tmp_path / "unsloth-Qwen3.6-35B-A3B-GGUF"
    moe_dir.mkdir()
    _gguf(str(moe_dir / "Qwen3.6-35B-A3B-UD-Q4_K_XL.gguf"), [
        kv_str("general.architecture", "qwen3moe"),
        kv_str("general.name", "Qwen3.6-35B-A3B"),
        kv_u32("qwen3moe.block_count", 48),
        kv_u32("qwen3moe.expert_count", 128),
        kv_u32("qwen3moe.expert_used_count", 8),
        kv_u32("qwen3moe.context_length", 262144),
    ])
    dense_dir = tmp_path / "dense-sub"
    dense_dir.mkdir()
    _gguf(str(dense_dir / "Mistral-7B-Instruct-v0.3.Q5_K_M.gguf"), [
        kv_str("general.architecture", "llama"),
        kv_u32("llama.block_count", 32),
        kv_u32("llama.context_length", 32768),
    ])
    shard_dir = tmp_path / "shards"
    shard_dir.mkdir()
    for i in (1, 2):
        _gguf(str(shard_dir / f"Big-0000{i}-of-00002.gguf"), [kv_str("general.architecture", "llama")])
    return tmp_path


def test_derive_params_keeps_user_flags_for_moe_only(tmp_path):
    from localbench import server_ctl

    root = _make_tree(tmp_path)
    found = server_ctl.find_ggufs(str(root))
    qwen = next(m for m in found if m.is_moe)
    dense = next(m for m in found if not m.is_moe and not m.shards)
    user = "-ngl 99 -ncmoe 40 -fa 1 -b 4096 -ub 2048 -c 49152 -t 6"

    moe_params = server_ctl.derive_params(qwen, user)
    assert moe_params.ncmoe == 40 and moe_params.ctx == 49152 and moe_params.threads == 6

    dense_params = server_ctl.derive_params(dense, user)
    # -ncmoe nie ma sensu dla modeli gestych, ale -t dziedziczymy z konfiguracji uzytkownika
    assert dense_params.ncmoe is None
    assert dense_params.threads == 6
    assert dense_params.ctx <= 32768

