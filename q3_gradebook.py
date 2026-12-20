# Name: Soumya Sahu
# Roll Number: RU-25-11450
# Unit: 1
# Question Number: 1.3
# Title: Immutable Student Gradebook Analytics


def grade_for(pct):
    if pct >= 90:
        return "A"
    elif pct >= 75:
        return "B"
    elif pct >= 60:
        return "C"
    elif pct >= 40:
        return "D"
    return "F"


def read_int(prompt, lo, hi):
    while True:
        try:
            v = int(input(prompt))
        except ValueError:
            print("  Please enter a whole number.")
            continue
        if lo <= v <= hi:
            return v
        print(f"  Value must be between {lo} and {hi}.")


def main():
    n = read_int("Number of students: ", 1, 100)
    students = ()  # nested tuple: (roll_no, name, (m1, m2, m3, m4))
    for i in range(1, n + 1):
        print(f"\nStudent {i}")
        roll_no = read_int("  Roll no: ", 1, 10 ** 6)
        name = input("  Name: ").strip()
        marks = tuple(read_int(f"  Marks in subject {s} (0-100): ", 0, 100) for s in range(1, 5))
        students += ((roll_no, name, marks),)

    # tuple unpacking in loops
    results = ()
    for roll_no, name, (m1, m2, m3, m4) in students:
        total = m1 + m2 + m3 + m4
        pct = total / 4
        passed_all = all(m >= 40 for m in (m1, m2, m3, m4))
        results += ((roll_no, name, total, pct, grade_for(pct), passed_all),)

    print("\n" + "=" * 62)
    print(f"{'Roll':<6}{'Name':<16}{'Total':>7}{'Percent':>10}{'Grade':>7}{'AllPass':>9}")
    print("-" * 62)
    for roll_no, name, total, pct, grade, ok in results:
        print(f"{roll_no:<6}{name:<16}{total:>7}{pct:>9.2f}%{grade:>7}{'Yes' if ok else 'No':>9}")
    print("=" * 62)

    topper = max(results, key=lambda r: r[3])
    lowest = min(results, key=lambda r: r[3])
    print(f"Class topper : {topper[1]} ({topper[3]:.2f}%)")
    print(f"Lowest scorer: {lowest[1]} ({lowest[3]:.2f}%)")

    print("\nSubject-wise averages:")
    for s in range(4):
        avg = sum(st[2][s] for st in students) / n
        print(f"  Subject {s + 1}: {avg:.2f}")

    print(f"\nStudents passing all subjects: {sum(1 for r in results if r[5])}")

    ranked = tuple(r[1] for r in sorted(results, key=lambda r: r[3], reverse=True))
    print("\nRanked names (by percentage):")
    for rank, name in enumerate(ranked, start=1):
        print(f"  {rank}. {name}")
    print("Ranked tuple:", ranked)


if __name__ == "__main__":
    main()
