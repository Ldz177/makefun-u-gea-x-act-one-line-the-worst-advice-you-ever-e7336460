import os

# Selected from 28 candidates via pairwise elimination (see dev/candidates.md,
# not shipped). Winner logic: quoted falsifiable advice ("YouTube's free"),
# itemised damage (three floods, $6,100), and an ending that reverses the
# advice -- the plumber we were never to pay now has a house key and a
# parking spot. Avoids the crowded fake-it / trust-your-gut / text-your-ex pool.
LINE = (
    "'Never pay a plumber, YouTube's free,' Dad said; "
    "three floods and $6,100 later, ours has a house key and a parking spot."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
