"""One-line excuse for wearing pajamas all day.

Candidates considered:
1. I dressed for the job I want: professionally horizontal.
2. My laundry is clean; my motivation is still in the wash.
3. These aren't pajamas, they're a soft launch.
4. I promised my bed I'd be back in five minutes, and I keep my promises.
5. Getting dressed felt like a spoiler for a day that hadn't earned it.
6. My other clothes are in a meeting and refused to adjourn.
7. I checked the forecast: 100% chance of couch, so I dressed accordingly.
8. Technically I'm in uniform; night shift starts when I give up.
9. Getting dressed would imply I had plans, and I refuse to lie to my family.
10. I never started today, so it's still last night and I'm dressed on time.

The last wins: it reframes the whole day, so the pajamas become punctual
rather than lazy, and the twist lands in the final three words.
"""

import os

ENTRY = (
    "I didn't wear pajamas all day; I never started today, "
    "so it's still last night and I'm dressed perfectly on time."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200
    assert "\n" not in ENTRY and ENTRY.strip() == ENTRY
    path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
