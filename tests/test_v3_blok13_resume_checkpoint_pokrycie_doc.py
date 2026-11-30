"""Opis aktualnego kontraktu pokrycia zamiast dawnego ostrzeżenia B152."""
from pathlib import Path
from localbench.cli import cmd_resume


def test_resume_checkpoint_pokrycie_jest_wymienione():
    text=(Path(__file__).resolve().parents[1]/'README.md').read_text(encoding='utf-8').lower()
    assert 'declared-plan-v1' in text and '33,33%' in text
    assert 'audyt_resume_metadata.py' in text and 'nie uwierzytelniają' in text
    assert 'declared-plan-v1' in (cmd_resume.__doc__ or '').lower()
