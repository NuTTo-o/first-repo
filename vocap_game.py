import time
import streamlit as st

st.title("⏱️ เกมเติมศัพท์จับเวลา")

# 1. กำหนดค่าเริ่มต้นใน session_state ถ้ายังไม่มี
for i in range(1, 11):
    if f"ans{i}_val" not in st.session_state:
        st.session_state[f"ans{i}_val"] = ""

# 📌 ฟังก์ชันเคลียร์ค่าเมื่อกดปุ่มเริ่มใหม่
def reset_game():
    for i in range(1, 11):
        st.session_state[f"ans{i}_val"] = ""
    st.session_state.start = time.time()  # เริ่มเวลาใหม่
    st.session_state.is_ended = False  # ปิด Dialog


# ----------------------------------------------------
# 📌 ฟังก์ชัน MessageBox (Dialog)
# ----------------------------------------------------
@st.dialog("📊 สรุปผลการเล่นเกม")
def show_result_dialog(answers):
    st.balloons()
    score = 0
    correct_answers = [
        "apple",
        "fish",
        "peach",
        "cherry",
        "coconut",
        "avocado",
        "ruler",
        "books",
        "scissors",
        "backpack",
    ]

    for i, (answer, correct_answer) in enumerate(
        zip(answers, correct_answers), start=1
    ):
        user_answer = answer.strip().lower()
        if user_answer == correct_answer:
            st.success(f"✅ ข้อ {i}: ถูกต้อง")
            score += 1
        else:
            st.error(
                f"❌ ข้อ {i}: ยังไม่ถูกต้อง "
                f"(คำตอบที่ถูกต้องคือ '{correct_answer}')"
            )

    st.info(f"🏆 ได้คะแนนรวม: {score} คะแนน")

    if score == 10:
        st.success("🎉 You win!")
    else:
        st.error("💀 You lose!")


# ----------------------------------------------------
# 1. ปุ่มเริ่มเล่นเกม
# ----------------------------------------------------
st.button("🎮 เริ่มเล่นเกม", on_click=reset_game)

# 2. แถบแสดงเวลานับถอยหลัง
if "start" in st.session_state and not st.session_state.get("is_ended", False):
    time_left = int(30 - (time.time() - st.session_state.start))

    if time_left > 0:
        st.error(f"⏳ เหลือเวลา: {time_left} วินาที")
    else:
        st.session_state.is_ended = True
        st.rerun()

st.divider()

# 3. ช่องรับคำตอบ (ใช้ value ผูกกับตัวแปรตรงๆ เพื่อสั่งเคลียร์ได้)
questions = [
    ("ข้อ 1: An `a _ _ l e` a day keeps the doctor away. 🍎"),
    ("ข้อ 2: Cats love to eat `f _ s h`. 🐟"),
    ("ข้อ 3: A soft, round fruit with fuzzy skin. 🍑"),
    ("ข้อ 4: A small red fruit that often grows in pairs. 🍒"),
    ("ข้อ 5: A large brown fruit with white flesh and coconut water. 🥥"),
    ("ข้อ 6: A green fruit used in salad or to make guacamole. 🥑"),
    ("ข้อ 7: A tool used to measure length. 📏"),
    ("ข้อ 8: Objects that contain words and stories. 📚"),
    ("ข้อ 9: A tool used to cut paper or cloth. ✂️"),
    ("ข้อ 10: A bag carried on the back. 🎒"),
]

answers = []
for i, question in enumerate(questions, start=1):
    answer = st.text_input(
        question,
        value=st.session_state[f"ans{i}_val"],
    )
    st.session_state[f"ans{i}_val"] = answer
    answers.append(answer)


# 4. ปุ่มส่งคำตอบ
if "start" in st.session_state and not st.session_state.get("is_ended", False):
    if st.button("📥 ส่งคำตอบ"):
        st.session_state.is_ended = True
        st.rerun()

    time.sleep(1)
    st.rerun()

# 5. แสดง Dialog ผลลัพธ์
if st.session_state.get("is_ended", False):
    show_result_dialog(answers)

st.divider()
st.write("นาย ภูเก็ต ชมภูมิ่ง เลขที่ 32 ม.4/5")

