import json
import random

from qa_fuzz_strings import CATEGORIES, corpus, mutate, random_case
from qa_fuzz_strings.cli import main


def test_corpus_categories():
    for name, _items in CATEGORIES.items():
        assert corpus(name)
        assert all(entry["category"] == name for entry in corpus(name))
    assert len(corpus()) == sum(len(v) for v in CATEGORIES.values())
    assert any("DROP TABLE" in item["value"] for item in corpus("injections"))


def test_random_and_mutate_deterministic():
    first = random_case(seed=7)
    assert first == random_case(seed=7)
    mutated = mutate("hello", random.Random(1))
    assert isinstance(mutated, str)
    assert mutate("hello", random.Random(1)) == mutated


def test_cli(capsys):
    assert main(["injections", "--json"]) == 0
    payload = json.loads(capsys.readouterr().out)
    assert payload and all(p["category"] == "injections" for p in payload)
    assert main(["--random", "--seed", "3"]) == 0
