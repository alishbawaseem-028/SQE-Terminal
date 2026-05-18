# main.py

def average(marks):
    return sum(marks) / len(marks)


def grade(avg):
    if avg >= 80:
        return "A"
    elif avg >= 60:
        return "B"
    elif avg >= 50:
        return "C"
    else:
        return "F"


def result(marks):
    avg = average(marks)
    return {
        "avg": avg,
        "grade": grade(avg)
    }


if __name__ == "__main__":
    print(result([80, 70, 90]))