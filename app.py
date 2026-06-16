# app.py -- 우리 반 성적 분석 대시보드
# pandas, matplotlib 사용하지 않음

from pathlib import Path
import streamlit as st

from utils import (
    total_score,
    average_score,
    to_grade,
    grade_to_gpa,
    subject_average,
    subject_top,
    grade_distribution,
    rank_list,
    pass_rate,
)

st.set_page_config(page_title="성적 분석 대시보드", layout="wide")

SUBJECTS = ["국어", "영어", "수학"]

# app.py가 있는 폴더를 기준으로 banner.png를 찾음
APP_DIR = Path(__file__).parent
BANNER_PATH = APP_DIR / "banner.png"

# 배너 이미지가 있으면 출력, 없어도 앱이 멈추지 않게 처리
if BANNER_PATH.exists():
    st.image(str(BANNER_PATH), use_container_width=True)
else:
    st.warning("banner.png 파일이 없어 배너 이미지는 표시하지 않습니다.")

st.title("우리 반 성적 분석 대시보드")

# 처음 실행 시 샘플 학생 데이터 저장
if "students" not in st.session_state:
    st.session_state.students = [
        {"이름": "김민준", "국어": 92, "영어": 85, "수학": 78},
        {"이름": "이서연", "국어": 88, "영어": 90, "수학": 95},
        {"이름": "박도윤", "국어": 60, "영어": 55, "수학": 72},
        {"이름": "최지우", "국어": 100, "영어": 80, "수학": 90},
        {"이름": "정하준", "국어": 45, "영어": 60, "수학": 58},
    ]

students = st.session_state.students

# 상단 요약 지표
if len(students) > 0:
    student_avgs = []
    for stu in students:
        student_avgs.append(average_score(stu))
    overall_average = sum(student_avgs) / len(student_avgs)
else:
    overall_average = 0

col1, col2, col3 = st.columns(3)
col1.metric("응시 인원", f"{len(students)}명")
col2.metric("전체 평균", f"{overall_average:.2f}")
col3.metric("합격률", f"{pass_rate(students):.1f}%")

tab1, tab2, tab3, tab4 = st.tabs(
    ["학생입력", "학생별 성적표", "과목별 통계", "석차, 학점 분포"]
)

# --- Tab 1 : 학생 추가 ---
with tab1:
    st.header("학생 추가")

    name = st.text_input("이름")
    kor = st.number_input("국어", min_value=0, max_value=100, value=0, step=1)
    eng = st.number_input("영어", min_value=0, max_value=100, value=0, step=1)
    mat = st.number_input("수학", min_value=0, max_value=100, value=0, step=1)

    if st.button("추가"):
        if name.strip() == "":
            st.warning("이름을 입력하세요.")
        else:
            st.session_state.students.append(
                {
                    "이름": name.strip(),
                    "국어": int(kor),
                    "영어": int(eng),
                    "수학": int(mat),
                }
            )
            st.success(f"{name.strip()} 학생을 추가했습니다.")

    st.subheader("현재 명단")
    st.table(st.session_state.students)

# --- Tab 2 : 학생별 성적표 ---
with tab2:
    st.header("학생별 성적표")

    table = []
    for stu in students:
        total = total_score(stu)
        avg = average_score(stu)
        grade = to_grade(avg)

        if avg >= 60:
            result = "합격"
        else:
            result = "불합격"

        table.append(
            {
                "이름": stu["이름"],
                "국어": stu["국어"],
                "영어": stu["영어"],
                "수학": stu["수학"],
                "총점": total,
                "평균": round(avg, 2),
                "학점": grade,
                "평점": grade_to_gpa(grade),
                "합격여부": result,
            }
        )

    st.table(table)

# --- Tab 3 : 과목별 통계 ---
with tab3:
    st.header("과목별 통계")

    subject_table = []
    for subject in SUBJECTS:
        subject_table.append(
            {
                "과목": subject,
                "평균": round(subject_average(students, subject), 2),
                "최고점": subject_top(students, subject),
            }
        )

    st.table(subject_table)

    st.subheader("과목 평균 막대그래프")
    chart_data = []
    for subject in SUBJECTS:
        chart_data.append(
            {
                "과목": subject,
                "평균": subject_average(students, subject),
            }
        )

    st.bar_chart(chart_data, x="과목", y="평균", height=400)

# --- Tab 4 : 석차 & 학점 분포 ---
with tab4:
    st.header("석차")

    ranked = rank_list(students)
    rank_table = []
    rank = 1

    for stu in ranked:
        avg = average_score(stu)
        rank_table.append(
            {
                "석차": rank,
                "이름": stu["이름"],
                "총점": total_score(stu),
                "평균": round(avg, 2),
                "학점": to_grade(avg),
            }
        )
        rank += 1

    st.table(rank_table)

    st.header("학점 분포")
    dist = grade_distribution(students)

    dist_data = []
    for grade in ["A", "B", "C", "D", "F"]:
        dist_data.append(
            {
                "학점": grade,
                "인원": dist[grade],
            }
        )

    st.table(dist_data)

    st.subheader("학점 분포 막대그래프")
    st.bar_chart(dist_data, x="학점", y="인원", height=400)
