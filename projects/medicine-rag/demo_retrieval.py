"""Demonstrate product-scoped section retrieval with synthetic documents."""

import argparse
import re
import sqlite3


DOCUMENTS = (
    ("DEMO-001", "보관", "가상 검색 자료 A의 보관 항목입니다. 식별 색상은 파란색입니다.", "demo:A/storage"),
    ("DEMO-001", "품목 정보", "가상 검색 자료 A의 품목 분류는 예시 제품입니다.", "demo:A/product"),
    ("DEMO-002", "보관", "가상 검색 자료 B의 보관 항목입니다. 식별 색상은 초록색입니다.", "demo:B/storage"),
    ("DEMO-002", "포장", "가상 검색 자료 B의 포장 식별 기호는 B입니다.", "demo:B/package"),
)


def retrieve(question, item_id, top_k):
    terms = tuple(dict.fromkeys(re.findall(r"\w+", question.casefold())))
    if not terms:
        return []

    score = " + ".join(
        "(instr(lower(section), ?) > 0) + (instr(lower(body), ?) > 0)"
        for _ in terms
    )
    parameters = [term for term in terms for _ in range(2)]
    with sqlite3.connect(":memory:") as database:
        database.execute(
            "CREATE TABLE sections (item_id TEXT, section TEXT, body TEXT, source TEXT)"
        )
        database.executemany("INSERT INTO sections VALUES (?, ?, ?, ?)", DOCUMENTS)
        return database.execute(
            f"""
            WITH scored AS (
                SELECT item_id, section, body, source, {score} AS score
                FROM sections
                WHERE (? IS NULL OR item_id = ?)
            )
            SELECT item_id, section, body, source
            FROM scored WHERE score > 0
            ORDER BY score DESC, item_id, section
            LIMIT ?
            """,
            [*parameters, item_id, item_id, top_k],
        ).fetchall()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("question")
    parser.add_argument("--item-id", choices=("DEMO-001", "DEMO-002"))
    parser.add_argument("--top-k", type=int, default=3)
    args = parser.parse_args()
    if args.top_k < 1:
        parser.error("--top-k must be at least 1")

    matches = retrieve(args.question, args.item_id, args.top_k)
    if not matches:
        print("질문과 일치하는 근거가 없습니다.")
        return
    for index, (item_id, section, body, source) in enumerate(matches, start=1):
        print(f"[{index}] {item_id} | {section}\n{body}\n출처: {source}")


if __name__ == "__main__":
    main()
