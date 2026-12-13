import os

LINE = (
    "BTC $50,850 on Friday, December 18: positioning is one-sided short "
    "after the midweek flush, so spot dip-buying into thin pre-Christmas "
    "liquidity forces a short squeeze into quad witching."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
