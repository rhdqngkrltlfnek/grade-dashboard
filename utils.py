# utils.py -- 성적 분석 함수 모음
# pandas, matplotlib 사용하지 않음

GPA_TABLE = {"A": 4.5, "B": 4.0, "C": 3.0, "D": 2.0, "F": 0.0}


def total_score(student):
    """학생의 총점."""
    return student["국어"] + student["영어"] + student["수학"]


def average_score(student):
    """학생의 평균."""
    return total_score(student) / 3


def to_grade(avg):
    """평균을 학점으로 변환."""
    if avg >= 90:
        return "A"
    elif avg >= 80:
        return "B"
    elif avg >= 70:
        return "C"
    elif avg >= 60:
        return "D"
    else:
        return "F"


def grade_to_gpa(grade):
    """학점을 평점으로 변환."""
    return GPA_TABLE[grade]


def subject_average(students, subject):
    """과목 평균."""
    if len(students) == 0:
        return 0

    total = 0
    for stu in students:
        total += stu[subject]

    return total / len(students)


def subject_top(students, subject):
    """과목 최고점."""
    if len(students) == 0:
        return 0

    top = students[0][subject]
    for stu in students:
        if stu[subject] > top:
            top = stu[subject]

    return top


def grade_distribution(students):
    """학점별 인원."""
    dist = {"A": 0, "B": 0, "C": 0, "D": 0, "F": 0}

    for stu in students:
        avg = average_score(stu)
        grade = to_grade(avg)
        dist[grade] += 1

    return dist


def rank_list(students):
    """총점 기준 내림차순 정렬."""
    return sorted(students, key=lambda stu: total_score(stu), reverse=True)


def pass_rate(students, cutoff=60):
    """합격 비율(%)."""
    if len(students) == 0:
        return 0

    count = 0
    for stu in students:
        if average_score(stu) >= cutoff:
            count += 1

    return count / len(students) * 100
