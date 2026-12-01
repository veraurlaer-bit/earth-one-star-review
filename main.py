# Entry program for a make.fun one-line contest.
LINE = "One star. Advertised as a blue marble, arrived 71% water, the landlord never answers, and checkout takes 80 years with no refund. Would not renew."


def main():
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
