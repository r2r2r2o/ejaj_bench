"""test_0601_autobench_dry_run_lists_models — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.config import Settings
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


def test_autobench_dry_run_lists_models(tmp_path, capsys):
    from localbench.autobench import autobench
    from localbench.config import Settings

    root = _make_tree(tmp_path)
    out = autobench(models_dir=str(root), base_args="-ngl 99 -ncmoe 40 -fa 1 -b 4096 -ub 2048 -c 49152 -t 6",
                    llama_server=None, layers=["speed"], outdir=str(tmp_path / "out"),
                    settings=Settings(), dry_run=True)
    assert len(out["plan"]) == 3
    moe = next(p for p in out["plan"] if "Qwen" in p["name"])
    assert "-ncmoe 40" in moe["args"] and "-c 49152" in moe["args"]

