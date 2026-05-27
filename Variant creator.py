import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import random

# Global o'zgaruvchilar
file_path = None
test_count = 0
current_test_questions = []
all_answers = []
language = "uz"  # Default til

# Tarjimalar
translations = {
    "uz": {
        "title": "Test Yaratish Dasturi",
        "enter_question": "Savolni kiriting:",
        "enter_options": "Variantlarni kiriting:",
        "enter_correct": "To‘g‘ri javob (A/B/C/D):",
        "save_question": "Savolni Saqlash",
        "create_test": "Testni Yaratish",
        "clear": "Tozalash",
        "question_list": "Savollar Ro‘yxati",
        "success": "Muvaffaqiyat",
        "success_question": "Savol muvaffaqiyatli qo‘shildi!",
        "success_test": "Testlar muvaffaqiyatli saqlandi!",
        "error": "Xato",
        "error_fill": "Iltimos, barcha maydonlarni to‘ldiring va to‘g‘ri javobni tanlang!",
        "error_no_questions": "Hech qanday savol qo‘shilmadi!",
    },
    "en": {
        "title": "Test Creation Program",
        "enter_question": "Enter the question:",
        "enter_options": "Enter the options:",
        "enter_correct": "Correct answer (A/B/C/D):",
        "save_question": "Save Question",
        "create_test": "Create Test",
        "clear": "Clear",
        "question_list": "List of Questions",
        "success": "Success",
        "success_question": "Question added successfully!",
        "success_test": "Tests saved successfully!",
        "error": "Error",
        "error_fill": "Please fill in all fields and select a correct answer!",
        "error_no_questions": "No questions have been added!",
    },
    "ru": {
        "title": "Программа создания тестов",
        "enter_question": "Введите вопрос:",
        "enter_options": "Введите варианты ответов:",
        "enter_correct": "Правильный ответ (A/B/C/D):",
        "save_question": "Сохранить вопрос",
        "create_test": "Создать тест",
        "clear": "Очистить",
        "question_list": "Список вопросов",
        "success": "Успех",
        "success_question": "Вопрос успешно добавлен!",
        "success_test": "Тесты успешно сохранены!",
        "error": "Ошибка",
        "error_fill": "Пожалуйста, заполните все поля и выберите правильный ответ!",
        "error_no_questions": "Вопросы не добавлены!",
    }
}

# Tarjima funksiyasi
def t(key):
    return translations[language].get(key, key)

# Savolni saqlash funksiyasi
def save_question():
    global current_test_questions

    question = question_entry.get("1.0", tk.END).strip()
    options = [option1_entry.get().strip(), option2_entry.get().strip(),
               option3_entry.get().strip(), option4_entry.get().strip()]
    correct_answer = correct_answer_entry.get().strip().upper()

    if not question or not all(options) or correct_answer not in ["A", "B", "C", "D"]:
        messagebox.showwarning(t("error"), t("error_fill"))
        return

    current_test_questions.append({
        "question": question,
        "options": options,
        "correct_answer": correct_answer
    })

    messagebox.showinfo(t("success"), t("success_question"))
    update_results_display()
    clear_entries()

def clear_entries():
    question_entry.delete("1.0", tk.END)
    option1_entry.delete(0, tk.END)
    option2_entry.delete(0, tk.END)
    option3_entry.delete(0, tk.END)
    option4_entry.delete(0, tk.END)
    correct_answer_entry.delete(0, tk.END)

# Testni yaratish funksiyasi
def finalize_test():
    global current_test_questions, test_count, file_path, all_answers

    if not current_test_questions:
        messagebox.showwarning(t("error"), t("error_no_questions"))
        return

    file_path = filedialog.asksaveasfilename(defaultextension=".txt", filetypes=[("Text Files", "*.txt")])
    if not file_path:
        return

    all_answers.clear()
    with open(file_path, "w", encoding="utf-8") as file:
        test_count = 1
        create_test(file, test_count, current_test_questions, "Asosiy")
for i in range(4):  # 4 ta yangi test
            test_count += 1
            shuffled_questions = random.sample(current_test_questions, len(current_test_questions))
            create_test(file, test_count, shuffled_questions, f"Variant {test_count}")

        file.write("\nJavoblar:\n" + "="*40 + "\n")
        for answer in all_answers:
            file.write(answer + "\n")

    messagebox.showinfo(t("success"), t("success_test"))

def create_test(file, test_number, questions, title):
    file.write(f"\n{title}\n" + "="*40 + "\n")
    for idx, q in enumerate(questions, 1):
        shuffled_options = random.sample(q["options"], len(q["options"]))
        correct_index = q["options"].index(q["options"][ord(q["correct_answer"]) - ord("A")])
        new_correct_index = shuffled_options.index(q["options"][correct_index])
        all_answers.append(f"{title}, Savol {idx}: {chr(65 + new_correct_index)}")

        file.write(f"Savol {idx}: {q['question']}\n")
        file.write(f"A) {shuffled_options[0]:<20}   C) {shuffled_options[2]}\n")
        file.write(f"B) {shuffled_options[1]:<20}   D) {shuffled_options[3]}\n\n")
    
    # Har bir test betining pastki qismida #const yozuvini qo‘shish
    file.write(f"{'#const'.rjust(40)}\n\n")

# Natijalarni yangilash funksiyasi
def update_results_display():
    results_display.delete("1.0", tk.END)
    for idx, q in enumerate(current_test_questions, 1):
        results_display.insert(tk.END, f"{idx}. {q['question']}\n")
        results_display.insert(tk.END, f"   A) {q['options'][0]}\n")
        results_display.insert(tk.END, f"   B) {q['options'][1]}\n")
        results_display.insert(tk.END, f"   C) {q['options'][2]}\n")
        results_display.insert(tk.END, f"   D) {q['options'][3]}\n")
        results_display.insert(tk.END, f"   To‘g‘ri javob: {q['correct_answer']}\n\n")

# Tilni o'zgartirish funksiyasi
def change_language(new_language):
    global language 
    language = new_language
    refresh_texts()

# GUI matnlarini yangilash
def refresh_texts():
    root.title(t("title"))
    label_question.config(text=t("enter_question"))
    label_options.config(text=t("enter_options"))
    label_correct.config(text=t("enter_correct"))
    frame_question.config(text=t("question_list"))
    btn_save.config(text=t("save_question"))
    btn_finalize.config(text=t("create_test"))
    btn_clear.config(text=t("clear"))

    update_results_display()  # Natijalarni yangilash

# GUI yaratish
root = tk.Tk()
root.title(t("title"))
root.geometry("700x800")
root.configure(bg="#eaf6f6")

# Til tanlash menyusi
menu = tk.Menu(root)
root.config(menu=menu)
language_menu = tk.Menu(menu, tearoff=0, font=("Arial", 10))  # Kichikroq shrift
menu.add_cascade(label="tilni tanlang", menu=language_menu)
language_menu.add_command(label="O‘zbekcha", command=lambda: change_language("uz"))
language_menu.add_command(label="English", command=lambda: change_language("en"))
language_menu.add_command(label="Русский", command=lambda: change_language("ru"))

# Savollar maydoni
frame_question = ttk.LabelFrame(root, text=t("question_list"), padding=10)
frame_question.pack(padx=10, pady=10, fill="x")

label_question = ttk.Label(frame_question, text=t("enter_question"))
label_question.pack(anchor="w")
question_entry = tk.Text(frame_question, height=5, width=70)
question_entry.pack(pady=5)

label_options = ttk.Label(frame_question, text=t("enter_options"))
label_options.pack(anchor="w")
option1_entry = ttk.Entry(frame_question, width=60)
option1_entry.pack(pady=2)
option2_entry = ttk.Entry(frame_question, width=60)
option2_entry.pack(pady=2)
option3_entry = ttk.Entry(frame_question, width=60)
option3_entry.pack(pady=2)
option4_entry = ttk.Entry(frame_question, width=60)
option4_entry.pack(pady=2)

label_correct = ttk.Label(frame_question, text=t("enter_correct"))
label_correct.pack(anchor="w")
correct_answer_entry = ttk.Entry(frame_question, width=10)
correct_answer_entry.pack(pady=5)

# Tugmalar
frame_buttons = ttk.Frame(root)
frame_buttons.pack(pady=10)
btn_save = tk.Button(frame_buttons, text=t("save_question"), bg="#FFD700", font=("Arial", 9, "bold"), command=save_question)
btn_save.grid(row=0, column=0, padx=10)

btn_finalize = tk.Button(frame_buttons, text=t("create_test"), bg="#32CD32", font=("Arial", 9, "bold"), command=finalize_test)
btn_finalize.grid(row=0, column=1, padx=10)

btn_clear = tk.Button(frame_buttons, text=t("clear"), bg="#f0f0f0", font=("Arial", 9), command=clear_entries)
btn_clear.grid(row=0, column=2, padx=10)

# Natijalar maydoni
frame_results = ttk.LabelFrame(root, text=t("question_list"), padding=10)
frame_results.pack(padx=10, pady=10, fill="both", expand=True)

results_display = tk.Text(frame_results, height=15, wrap="word", state="normal")
results_display.pack(side="left", fill="both", expand=True)

scrollbar = ttk.Scrollbar(frame_results, command=results_display.yview)
scrollbar.pack(side="right", fill="y")
results_display.config(yscrollcommand=scrollbar.set)

# Dasturni ishga tushirish
refresh_texts()
root.mainloop()
