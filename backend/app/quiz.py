import random
import re

from app.security import sign, verify_sig

MAX_TOPIC_QUESTIONS = 20


def order_for(seed: str, key: str, n: int) -> list[int]:
    """Ko'rsatiladigan variantlar tartibi: order[k] = asl indeks."""
    rnd = random.Random(f"{seed}:{key}")
    order = list(range(n))
    rnd.shuffle(order)
    return order


def pick_questions(items: list[dict], seed: str) -> list[dict]:
    if len(items) <= MAX_TOPIC_QUESTIONS:
        return items
    rnd = random.Random(f"{seed}:sample")
    chosen = sorted(rnd.sample(range(len(items)), MAX_TOPIC_QUESTIONS))
    return [items[i] for i in chosen]


def public_questions(items: list[dict], seed: str) -> list[dict]:
    out = []
    for it in items:
        order = order_for(seed, it["key"], len(it["options"]))
        out.append({"key": it["key"], "q": it["q"], "options": [it["options"][i] for i in order]})
    return out


def grade(items: list[dict], seed: str, answers: list[int | None]) -> dict:
    results = []
    score = 0
    for idx, it in enumerate(items):
        order = order_for(seed, it["key"], len(it["options"]))
        picked = answers[idx] if idx < len(answers) else None
        valid = picked is not None and 0 <= picked < len(order)
        correct = bool(valid and order[picked] == it["c"])
        score += correct
        results.append({
            "key": it["key"],
            "selected": picked if valid else None,
            "correct": correct,
            "correct_index": order.index(it["c"]),
            "explanation": it.get("e"),
        })
    return {"score": score, "total": len(items), "results": results}


def new_seed() -> str:
    return random.SystemRandom().randbytes(8).hex()


def make_quiz_token(scope: str) -> tuple[str, str]:
    seed = new_seed()
    return seed, sign(scope, seed)


def check_token(scope: str, seed: str, sig: str) -> bool:
    return verify_sig(scope, seed, sig)


def norm(s: str) -> str:
    return re.sub(r"\s+", "", s).replace('"', "'").lower()
