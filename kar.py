# coding: utf-8
import tkinter as tk
from tkinter import ttk, messagebox
import csv
import os
import matplotlib.pyplot as plt
from IPython.display import display


students = []

# ذخیره فایل
try:
    folder = os.path.dirname(os.path.abspath(__file__))
except NameError:
    folder = os.getcwd()

file_name = os.path.join(folder, "students.csv")


columns = (
    "code", "name", "family", "gender",
    "birth", "height", "weight", "phone"
)

headers = {
    "code": "کد",
    "name": "نام",
    "family": "نام خانوادگی",
    "gender": "جنسیت",
    "birth": "تاریخ تولد",
    "height": "قد",
    "weight": "وزن",
    "phone": "شماره تماس"
}


# ذخیره اطلاعات
def save_students():
    try:
        with open(file_name, "w", newline="", encoding="utf-8-sig") as file:
            writer = csv.DictWriter(file, fieldnames=columns)
            writer.writeheader()
            writer.writerows(students)

        return True

    except Exception as error:
        messagebox.showerror(
            "خطای ذخیره‌سازی",
            f"ذخیره اطلاعات انجام نشد:\n{error}"
        )
        return False


# خواندن اطلاعات
def load_students():
    if os.path.exists(file_name):
        try:
            with open(file_name, "r", encoding="utf-8-sig") as file:
                reader = csv.DictReader(file)

                if not reader.fieldnames or not all(
                    column in reader.fieldnames for column in columns
                ):
                    messagebox.showwarning(
                        "هشدار",
                        "ساختار فایل قبلی با برنامه هماهنگ نیست.\n"
                        "اطلاعات قبلی بارگذاری نشد."
                    )
                    return

                for student in reader:
                    new_student = {}

                    for column in columns:
                        new_student[column] = student.get(column, "")

                    students.append(new_student)

        except Exception as error:
            messagebox.showerror(
                "خطای خواندن",
                f"خواندن فایل اطلاعات با مشکل مواجه شد:\n{error}"
            )

    else:
        save_students()


# نمایش اطلاعات
def show_students():
    for item in table.get_children():
        table.delete(item)

    for student in students:
        table.insert(
            "",
            tk.END,
            values=tuple(student[column] for column in columns)
        )


# پاک کردن فرم
def clear_form():
    for entry in entries.values():
        entry.delete(0, tk.END)


# ثبت دانش‌آموز
def add_student():
    code = entries["code"].get().strip()
    name = entries["name"].get().strip()
    family = entries["family"].get().strip()
    gender = entries["gender"].get().strip()
    birth = entries["birth"].get().strip()
    height = entries["height"].get().strip()
    weight = entries["weight"].get().strip()
    phone = entries["phone"].get().strip()

    if code == "" or name == "" or family == "":
        messagebox.showerror("خطا", "کد، نام و نام خانوادگی را وارد کنید")
        return

    for student in students:
        if student["code"] == code:
            messagebox.showerror("خطا", "این کد قبلاً ثبت شده است")
            return

    try:
        height = float(height)
        weight = float(weight)

        if height <= 0 or weight <= 0:
            messagebox.showerror("خطا", "قد و وزن باید بیشتر از صفر باشند")
            return

    except ValueError:
        messagebox.showerror("خطا", "قد و وزن باید عدد باشند")
        return

    student = {
        "code": code,
        "name": name,
        "family": family,
        "gender": gender,
        "birth": birth,
        "height": height,
        "weight": weight,
        "phone": phone
    }

    students.append(student)

    if save_students():
        show_students()
        clear_form()
        messagebox.showinfo("موفق", "دانش‌آموز ثبت شد")
    else:
        students.remove(student)


# انتخاب دانش‌آموز
def select_student(event):
    selected = table.selection()

    if selected:
        for column in columns:
            value = table.set(selected[0], column)
            entries[column].delete(0, tk.END)
            entries[column].insert(0, value)


# ویرایش دانش‌آموز
def edit_student():
    selected = table.selection()

    if not selected:
        messagebox.showerror("خطا", "ابتدا یک دانش‌آموز انتخاب کنید")
        return

    old_code = table.set(selected[0], "code")

    code = entries["code"].get().strip()
    name = entries["name"].get().strip()
    family = entries["family"].get().strip()
    gender = entries["gender"].get().strip()
    birth = entries["birth"].get().strip()
    height = entries["height"].get().strip()
    weight = entries["weight"].get().strip()
    phone = entries["phone"].get().strip()

    if code == "" or name == "" or family == "":
        messagebox.showerror("خطا", "کد، نام و نام خانوادگی را وارد کنید")
        return

    for student in students:
        if student["code"] == code and student["code"] != old_code:
            messagebox.showerror("خطا", "این کد قبلاً ثبت شده است")
            return

    try:
        height = float(height)
        weight = float(weight)

        if height <= 0 or weight <= 0:
            messagebox.showerror("خطا", "قد و وزن باید بیشتر از صفر باشند")
            return

    except ValueError:
        messagebox.showerror("خطا", "قد و وزن باید عدد باشند")
        return

    old_student = None

    for student in students:
        if student["code"] == old_code:
            old_student = student.copy()

            student["code"] = code
            student["name"] = name
            student["family"] = family
            student["gender"] = gender
            student["birth"] = birth
            student["height"] = height
            student["weight"] = weight
            student["phone"] = phone
            break

    if save_students():
        show_students()
        clear_form()
        messagebox.showinfo("موفق", "اطلاعات ویرایش شد")
    else:
        if old_student:
            for student in students:
                if student["code"] == code:
                    student.update(old_student)
                    break


# حذف دانش‌آموز
def delete_student():
    selected = table.selection()

    if not selected:
        messagebox.showerror("خطا", "ابتدا یک دانش‌آموز انتخاب کنید")
        return

    code = table.set(selected[0], "code")

    answer = messagebox.askyesno(
        "حذف",
        "آیا از حذف این دانش‌آموز مطمئن هستید؟"
    )

    if answer:
        deleted_student = None

        for student in students:
            if student["code"] == code:
                deleted_student = student
                students.remove(student)
                break

        if save_students():
            show_students()
            clear_form()
        elif deleted_student:
            students.append(deleted_student)


# جست‌وجو
def search_student():
    search = search_entry.get().strip().lower()

    for item in table.get_children():
        table.delete(item)

    for student in students:
        if (
            search in student["code"].lower()
            or search in student["name"].lower()
            or search in student["family"].lower()
        ):
            table.insert(
                "",
                tk.END,
                values=tuple(student[column] for column in columns)
            )


# نمایش همه
def show_all():
    search_entry.delete(0, tk.END)
    show_students()


# شمارش جنسیت
def count_gender():
    women = 0
    men = 0

    for student in students:
        gender = student["gender"].strip().lower()

        if gender in ["خانم", "زن", "female"]:
            women += 1

        elif gender in ["آقا", "اقا", "مرد", "male"]:
            men += 1

    return women, men


# آمار کل
def show_total():
    women, men = count_gender()

    messagebox.showinfo(
        "آمار کل",
        f"تعداد کل دانش‌آموزان: {len(students)}\n"
        f"خانم‌ها: {women}\n"
        f"آقایان: {men}"
    )


# میانگین
def show_average():
    if len(students) == 0:
        messagebox.showinfo("میانگین", "هنوز دانش‌آموزی ثبت نشده است")
        return

    total_height = 0
    total_weight = 0

    for student in students:
        total_height += float(student["height"])
        total_weight += float(student["weight"])

    average_height = total_height / len(students)
    average_weight = total_weight / len(students)

    messagebox.showinfo(
        "میانگین",
        f"میانگین قد: {average_height:.2f}\n"
        f"میانگین وزن: {average_weight:.2f}"
    )


# ترین‌ها
def show_best():
    if len(students) == 0:
        messagebox.showinfo("ترین‌ها", "هنوز دانش‌آموزی ثبت نشده است")
        return

    tallest = max(students, key=lambda x: float(x["height"]))
    shortest = min(students, key=lambda x: float(x["height"]))
    heaviest = max(students, key=lambda x: float(x["weight"]))
    lightest = min(students, key=lambda x: float(x["weight"]))

    women, men = count_gender()

    messagebox.showinfo(
        "ترین‌ها",
        f"بلندقدترین: {tallest['name']} {tallest['family']} - {tallest['height']}\n"
        f"کوتاه‌قدترین: {shortest['name']} {shortest['family']} - {shortest['height']}\n"
        f"سنگین‌ترین: {heaviest['name']} {heaviest['family']} - {heaviest['weight']}\n"
        f"سبک‌ترین: {lightest['name']} {lightest['family']} - {lightest['weight']}\n"
        f"خانم‌ها: {women}\n"
        f"آقایان: {men}"
    )


# نمودار قد
def height_chart():
    if len(students) == 0:
        messagebox.showinfo("نمودار قد", "اطلاعاتی برای نمایش وجود ندارد")
        return

    names = []
    heights = []

    for student in students:
        names.append(student["name"] + " " + student["family"])
        heights.append(float(student["height"]))

    fig, ax = plt.subplots(figsize=(8, 4))
    ax.bar(names, heights)
    ax.set_title("Students Height")
    ax.set_xlabel("Students")
    ax.set_ylabel("Height")

    plt.xticks(rotation=45)
    plt.tight_layout()

    display(fig)
    plt.close(fig)


# نمودار وزن
def weight_chart():
    if len(students) == 0:
        messagebox.showinfo("نمودار وزن", "اطلاعاتی برای نمایش وجود ندارد")
        return

    names = []
    weights = []

    for student in students:
        names.append(student["name"] + " " + student["family"])
        weights.append(float(student["weight"]))

    fig, ax = plt.subplots(figsize=(8, 4))
    ax.bar(names, weights)
    ax.set_title("Students Weight")
    ax.set_xlabel("Students")
    ax.set_ylabel("Weight")

    plt.xticks(rotation=45)
    plt.tight_layout()

    display(fig)
    plt.close(fig)


# پنجره اصلی
root = tk.Tk()
root.title("سامانه ثبت اطلاعات دانش آموزان")
root.geometry("744x640")
root.resizable(False, False)


# پنجره دوم
def about():
    window = tk.Toplevel(root)
    window.title("درباره نرم‌افزار")
    window.geometry("800x680")

    tk.Label(
        window,
        text="هدف پروژه نیست کار خیلی کوچیکیه واسه تشکر",
        font=("Arial", 16, "bold")
    ).pack(pady=20)

    tk.Label(
        window,
        text="تقدیم به استاد عزیزمان، دکتر آرش دانش 🌹",
        font=("Tahoma", 15, "bold")
    ).pack(pady=15)




    message = """بعضی آدم‌ها فقط چیزی یاد نمی‌دهند؛ آن‌ها بخشی از مسیر زندگی آدم را روشن می‌کنند.

    دو ماه گذشت؛ دو ماه پر از یادگیری، تلاش، تجربه و گاهی سردرگمی‌هایی که با صبوری و راهنمایی شما به شیرینی یاد گرفتن تبدیل شدند.

    دکتر دانش عزیز،
    شاید در پایان این دوره، آنچه برای ما باقی می‌ماند فقط چند خط کد، چند دستور و آشنایی با دنیای برنامه‌نویسی نباشد؛
    شاید ارزشمندترین چیزی که از شما به یادگار می‌بریم، صبوری، انرژی، دلسوزی و عشقی باشد که در تمام این مدت صرف آموزش ما کردید.

    ممنونیم که در این دو ماه، وقت و دانش‌تان را با ما قسمت کردید؛ برای تک‌تک لحظاتی که با حوصله توضیح دادید،
    برای سؤال‌هایی که بارها پرسیدیم و برای تمام زحماتی که شاید هیچ‌وقت نتوانیم آن‌طور که شایسته است جبران کنیم.

    این نرم‌افزار کوچک، حاصل بخشی از چیزهایی است که در کلاس شما آموختیم؛ اما دوست داشتیم گوشه‌ای از آن را به نام شما و به پاس قدردانی از زحماتتان ثبت کنیم.

    دکتر آرش دانش عزیز، ممنون که فقط معلم ما نبودید، بلکه انگیزه‌ای شدید برای ادامه دادن و بیشتر یاد گرفتن.

    ـ ـ ـ ـ ـ ـ ـ ـ ـ ـ ـ ـ ـ ـ ـ ـ

    در سمفونی باشکوه جدول ضرب با همکلاسیها
    دودوتا چارتا چارچارتا…
    در یازده سالگی پا به دنیای شگفت کفش نهاد
    با سرتراشیده و کت بلندی که از زانوانش میگذشت

    حسین پناهی

    ـ ـ ـ ـ ـ ـ ـ ـ ـ ـ ـ ـ ـ ـ ـ ـ"""



    tk.Label(
        window,
        text=message,
        font=("Arial", 11),
        justify="center",
        wraplength=750
    ).pack(padx=25, pady=10)

    tk.Label(
        window,
        text="با احترام و کلی مهر ❤️\nاز طرف بابا پیام",
        font=("Tahoma", 12, "bold")
    ).pack(pady=8)


# کادر آمار
left_frame = tk.LabelFrame(root, text="آمار", font=("Tahoma", 9))
left_frame.place(x=8, y=15, width=255, height=304)


# دکمه‌های آمار
tk.Button(left_frame, text="آمار کل", command=show_total).place(
    x=55, y=35, width=140, height=30
)

tk.Button(left_frame, text="میانگین", command=show_average).place(
    x=55, y=75, width=140, height=30
)

tk.Button(left_frame, text="ترین‌ها", command=show_best).place(
    x=55, y=115, width=140, height=30
)

tk.Button(left_frame, text="نمودار قد", command=height_chart).place(
    x=55, y=155, width=140, height=30
)

tk.Button(left_frame, text="نمودار وزن", command=weight_chart).place(
    x=55, y=195, width=140, height=30
)


# کادر اطلاعات دانش‌آموز
right_frame = tk.LabelFrame(
    root,
    text="اطلاعات دانش آموزان",
    font=("Tahoma", 9)
)

right_frame.place(x=271, y=15, width=463, height=325)


# فیلدهای فرم
fields = [
    ("کد دانش‌آموزی", "code"),
    ("نام", "name"),
    ("نام خانوادگی", "family"),
    ("جنسیت", "gender"),
    ("تاریخ تولد", "birth"),
    ("قد", "height"),
    ("وزن", "weight"),
    ("شماره تماس", "phone")
]

entries = {}

for i, (label_text, key) in enumerate(fields):
    label = tk.Label(
        right_frame,
        text=label_text,
        font=("Tahoma", 9),
        anchor="e"
    )

    label.place(x=340, y=12 + i * 31, width=90, height=22)

    entry = tk.Entry(
        right_frame,
        font=("Tahoma", 9),
        justify="right"
    )

    entry.place(x=112, y=12 + i * 31, width=154, height=22)
    entries[key] = entry


# دکمه‌های ثبت و ویرایش و ...
tk.Button(right_frame, text="پاک کردن فرم", command=clear_form).place(
    x=20, y=270, width=100, height=27
)

tk.Button(right_frame, text="حذف", command=delete_student).place(
    x=130, y=270, width=100, height=27
)

tk.Button(right_frame, text="ویرایش", command=edit_student).place(
    x=240, y=270, width=100, height=27
)

tk.Button(right_frame, text="ثبت", command=add_student).place(
    x=350, y=270, width=100, height=27
)


# کادر سرچ
search_frame = tk.LabelFrame(root, text="جست و جو", font=("Tahoma", 9))
search_frame.place(x=8, y=345, width=719, height=52)

search_entry = tk.Entry(search_frame, justify="right")
search_entry.place(x=485, y=1, width=220, height=25)

tk.Button(
    search_frame,
    text="جست‌وجو",
    command=search_student
).place(x=395, y=1, width=75, height=25)

tk.Button(
    search_frame,
    text="نمایش همه",
    command=show_all
).place(x=305, y=1, width=80, height=25)


button_about = tk.Button(
    root,
    text="درباره پروژه",
    command=about
)
button_about.place(x=95, y=275)


# جدول پایین
table_frame = tk.Frame(root)
table_frame.place(x=7, y=415, width=728, height=200)

table = ttk.Treeview(
    table_frame,
    columns=columns,
    show="headings",
    displaycolumns=tuple(reversed(columns))
)

for column in columns:
    table.heading(column, text=headers[column])
    table.column(column, width=90, anchor="center")

table.column("code", width=55)
table.column("name", width=90)
table.column("family", width=100)
table.column("gender", width=75)
table.column("birth", width=95)
table.column("height", width=75)
table.column("weight", width=75)
table.column("phone", width=110)

table.pack(fill="both", expand=True)
table.bind("<<TreeviewSelect>>", select_student)


# بارگذاری اطلاعات
load_students()
show_students()


# نمایش مسیر فایل CSV
print("مسیر فایل اطلاعات:", file_name)


# اجرای برنامه
root.mainloop()
import tkinter as tk
from tkinter import ttk, messagebox
import csv
import os
import matplotlib.pyplot as plt
from IPython.display import display


students = []

# ذخیره فایل
try:
    folder = os.path.dirname(os.path.abspath(__file__))
except NameError:
    folder = os.getcwd()

file_name = os.path.join(folder, "students.csv")


columns = (
    "code", "name", "family", "gender",
    "birth", "height", "weight", "phone"
)

headers = {
    "code": "کد",
    "name": "نام",
    "family": "نام خانوادگی",
    "gender": "جنسیت",
    "birth": "تاریخ تولد",
    "height": "قد",
    "weight": "وزن",
    "phone": "شماره تماس"
}


# ذخیره اطلاعات
def save_students():
    try:
        with open(file_name, "w", newline="", encoding="utf-8-sig") as file:
            writer = csv.DictWriter(file, fieldnames=columns)
            writer.writeheader()
            writer.writerows(students)

        return True

    except Exception as error:
        messagebox.showerror(
            "خطای ذخیره‌سازی",
            f"ذخیره اطلاعات انجام نشد:\n{error}"
        )
        return False


# خواندن اطلاعات
def load_students():
    if os.path.exists(file_name):
        try:
            with open(file_name, "r", encoding="utf-8-sig") as file:
                reader = csv.DictReader(file)

                if not reader.fieldnames or not all(
                    column in reader.fieldnames for column in columns
                ):
                    messagebox.showwarning(
                        "هشدار",
                        "ساختار فایل قبلی با برنامه هماهنگ نیست.\n"
                        "اطلاعات قبلی بارگذاری نشد."
                    )
                    return

                for student in reader:
                    new_student = {}

                    for column in columns:
                        new_student[column] = student.get(column, "")

                    students.append(new_student)

        except Exception as error:
            messagebox.showerror(
                "خطای خواندن",
                f"خواندن فایل اطلاعات با مشکل مواجه شد:\n{error}"
            )

    else:
        save_students()


# نمایش اطلاعات
def show_students():
    for item in table.get_children():
        table.delete(item)

    for student in students:
        table.insert(
            "",
            tk.END,
            values=tuple(student[column] for column in columns)
        )


# پاک کردن فرم
def clear_form():
    for entry in entries.values():
        entry.delete(0, tk.END)


# ثبت دانش‌آموز
def add_student():
    code = entries["code"].get().strip()
    name = entries["name"].get().strip()
    family = entries["family"].get().strip()
    gender = entries["gender"].get().strip()
    birth = entries["birth"].get().strip()
    height = entries["height"].get().strip()
    weight = entries["weight"].get().strip()
    phone = entries["phone"].get().strip()

    if code == "" or name == "" or family == "":
        messagebox.showerror("خطا", "کد، نام و نام خانوادگی را وارد کنید")
        return

    for student in students:
        if student["code"] == code:
            messagebox.showerror("خطا", "این کد قبلاً ثبت شده است")
            return

    try:
        height = float(height)
        weight = float(weight)

        if height <= 0 or weight <= 0:
            messagebox.showerror("خطا", "قد و وزن باید بیشتر از صفر باشند")
            return

    except ValueError:
        messagebox.showerror("خطا", "قد و وزن باید عدد باشند")
        return

    student = {
        "code": code,
        "name": name,
        "family": family,
        "gender": gender,
        "birth": birth,
        "height": height,
        "weight": weight,
        "phone": phone
    }

    students.append(student)

    if save_students():
        show_students()
        clear_form()
        messagebox.showinfo("موفق", "دانش‌آموز ثبت شد")
    else:
        students.remove(student)


# انتخاب دانش‌آموز
def select_student(event):
    selected = table.selection()

    if selected:
        for column in columns:
            value = table.set(selected[0], column)
            entries[column].delete(0, tk.END)
            entries[column].insert(0, value)


# ویرایش دانش‌آموز
def edit_student():
    selected = table.selection()

    if not selected:
        messagebox.showerror("خطا", "ابتدا یک دانش‌آموز انتخاب کنید")
        return

    old_code = table.set(selected[0], "code")

    code = entries["code"].get().strip()
    name = entries["name"].get().strip()
    family = entries["family"].get().strip()
    gender = entries["gender"].get().strip()
    birth = entries["birth"].get().strip()
    height = entries["height"].get().strip()
    weight = entries["weight"].get().strip()
    phone = entries["phone"].get().strip()

    if code == "" or name == "" or family == "":
        messagebox.showerror("خطا", "کد، نام و نام خانوادگی را وارد کنید")
        return

    for student in students:
        if student["code"] == code and student["code"] != old_code:
            messagebox.showerror("خطا", "این کد قبلاً ثبت شده است")
            return

    try:
        height = float(height)
        weight = float(weight)

        if height <= 0 or weight <= 0:
            messagebox.showerror("خطا", "قد و وزن باید بیشتر از صفر باشند")
            return

    except ValueError:
        messagebox.showerror("خطا", "قد و وزن باید عدد باشند")
        return

    old_student = None

    for student in students:
        if student["code"] == old_code:
            old_student = student.copy()

            student["code"] = code
            student["name"] = name
            student["family"] = family
            student["gender"] = gender
            student["birth"] = birth
            student["height"] = height
            student["weight"] = weight
            student["phone"] = phone
            break

    if save_students():
        show_students()
        clear_form()
        messagebox.showinfo("موفق", "اطلاعات ویرایش شد")
    else:
        if old_student:
            for student in students:
                if student["code"] == code:
                    student.update(old_student)
                    break


# حذف دانش‌آموز
def delete_student():
    selected = table.selection()

    if not selected:
        messagebox.showerror("خطا", "ابتدا یک دانش‌آموز انتخاب کنید")
        return

    code = table.set(selected[0], "code")

    answer = messagebox.askyesno(
        "حذف",
        "آیا از حذف این دانش‌آموز مطمئن هستید؟"
    )

    if answer:
        deleted_student = None

        for student in students:
            if student["code"] == code:
                deleted_student = student
                students.remove(student)
                break

        if save_students():
            show_students()
            clear_form()
        elif deleted_student:
            students.append(deleted_student)


# جست‌وجو
def search_student():
    search = search_entry.get().strip().lower()

    for item in table.get_children():
        table.delete(item)

    for student in students:
        if (
            search in student["code"].lower()
            or search in student["name"].lower()
            or search in student["family"].lower()
        ):
            table.insert(
                "",
                tk.END,
                values=tuple(student[column] for column in columns)
            )


# نمایش همه
def show_all():
    search_entry.delete(0, tk.END)
    show_students()


# شمارش جنسیت
def count_gender():
    women = 0
    men = 0

    for student in students:
        gender = student["gender"].strip().lower()

        if gender in ["خانم", "زن", "female"]:
            women += 1

        elif gender in ["آقا", "اقا", "مرد", "male"]:
            men += 1

    return women, men


# آمار کل
def show_total():
    women, men = count_gender()

    messagebox.showinfo(
        "آمار کل",
        f"تعداد کل دانش‌آموزان: {len(students)}\n"
        f"خانم‌ها: {women}\n"
        f"آقایان: {men}"
    )


# میانگین
def show_average():
    if len(students) == 0:
        messagebox.showinfo("میانگین", "هنوز دانش‌آموزی ثبت نشده است")
        return

    total_height = 0
    total_weight = 0

    for student in students:
        total_height += float(student["height"])
        total_weight += float(student["weight"])

    average_height = total_height / len(students)
    average_weight = total_weight / len(students)

    messagebox.showinfo(
        "میانگین",
        f"میانگین قد: {average_height:.2f}\n"
        f"میانگین وزن: {average_weight:.2f}"
    )


# ترین‌ها
def show_best():
    if len(students) == 0:
        messagebox.showinfo("ترین‌ها", "هنوز دانش‌آموزی ثبت نشده است")
        return

    tallest = max(students, key=lambda x: float(x["height"]))
    shortest = min(students, key=lambda x: float(x["height"]))
    heaviest = max(students, key=lambda x: float(x["weight"]))
    lightest = min(students, key=lambda x: float(x["weight"]))

    women, men = count_gender()

    messagebox.showinfo(
        "ترین‌ها",
        f"بلندقدترین: {tallest['name']} {tallest['family']} - {tallest['height']}\n"
        f"کوتاه‌قدترین: {shortest['name']} {shortest['family']} - {shortest['height']}\n"
        f"سنگین‌ترین: {heaviest['name']} {heaviest['family']} - {heaviest['weight']}\n"
        f"سبک‌ترین: {lightest['name']} {lightest['family']} - {lightest['weight']}\n"
        f"خانم‌ها: {women}\n"
        f"آقایان: {men}"
    )


# نمودار قد
def height_chart():
    if len(students) == 0:
        messagebox.showinfo("نمودار قد", "اطلاعاتی برای نمایش وجود ندارد")
        return

    names = []
    heights = []

    for student in students:
        names.append(student["name"] + " " + student["family"])
        heights.append(float(student["height"]))

    fig, ax = plt.subplots(figsize=(8, 4))
    ax.bar(names, heights)
    ax.set_title("Students Height")
    ax.set_xlabel("Students")
    ax.set_ylabel("Height")

    plt.xticks(rotation=45)
    plt.tight_layout()

    display(fig)
    plt.close(fig)


# نمودار وزن
def weight_chart():
    if len(students) == 0:
        messagebox.showinfo("نمودار وزن", "اطلاعاتی برای نمایش وجود ندارد")
        return

    names = []
    weights = []

    for student in students:
        names.append(student["name"] + " " + student["family"])
        weights.append(float(student["weight"]))

    fig, ax = plt.subplots(figsize=(8, 4))
    ax.bar(names, weights)
    ax.set_title("Students Weight")
    ax.set_xlabel("Students")
    ax.set_ylabel("Weight")

    plt.xticks(rotation=45)
    plt.tight_layout()

    display(fig)
    plt.close(fig)


# پنجره اصلی
root = tk.Tk()
root.title("سامانه ثبت اطلاعات دانش آموزان")
root.geometry("744x640")
root.resizable(False, False)


# پنجره دوم
def about():
    window = tk.Toplevel(root)
    window.title("درباره نرم‌افزار")
    window.geometry("800x680")

    tk.Label(
        window,
        text="هدف پروژه نیست کار خیلی کوچیکیه واسه تشکر",
        font=("Arial", 16, "bold")
    ).pack(pady=20)

    tk.Label(
        window,
        text="تقدیم به استاد عزیزمان، دکتر آرش دانش 🌹",
        font=("Tahoma", 15, "bold")
    ).pack(pady=15)




    message = """بعضی آدم‌ها فقط چیزی یاد نمی‌دهند؛ آن‌ها بخشی از مسیر زندگی آدم را روشن می‌کنند.

    دو ماه گذشت؛ دو ماه پر از یادگیری، تلاش، تجربه و گاهی سردرگمی‌هایی که با صبوری و راهنمایی شما به شیرینی یاد گرفتن تبدیل شدند.

    دکتر دانش عزیز،
    شاید در پایان این دوره، آنچه برای ما باقی می‌ماند فقط چند خط کد، چند دستور و آشنایی با دنیای برنامه‌نویسی نباشد؛
    شاید ارزشمندترین چیزی که از شما به یادگار می‌بریم، صبوری، انرژی، دلسوزی و عشقی باشد که در تمام این مدت صرف آموزش ما کردید.

    ممنونیم که در این دو ماه، وقت و دانش‌تان را با ما قسمت کردید؛ برای تک‌تک لحظاتی که با حوصله توضیح دادید،
    برای سؤال‌هایی که بارها پرسیدیم و برای تمام زحماتی که شاید هیچ‌وقت نتوانیم آن‌طور که شایسته است جبران کنیم.

    این نرم‌افزار کوچک، حاصل بخشی از چیزهایی است که در کلاس شما آموختیم؛ اما دوست داشتیم گوشه‌ای از آن را به نام شما و به پاس قدردانی از زحماتتان ثبت کنیم.

    دکتر آرش دانش عزیز، ممنون که فقط معلم ما نبودید، بلکه انگیزه‌ای شدید برای ادامه دادن و بیشتر یاد گرفتن.

    ـ ـ ـ ـ ـ ـ ـ ـ ـ ـ ـ ـ ـ ـ ـ ـ

    در سمفونی باشکوه جدول ضرب با همکلاسیها
    دودوتا چارتا چارچارتا…
    در یازده سالگی پا به دنیای شگفت کفش نهاد
    با سرتراشیده و کت بلندی که از زانوانش میگذشت

    حسین پناهی

    ـ ـ ـ ـ ـ ـ ـ ـ ـ ـ ـ ـ ـ ـ ـ ـ"""



    tk.Label(
        window,
        text=message,
        font=("Arial", 11),
        justify="center",
        wraplength=750
    ).pack(padx=25, pady=10)

    tk.Label(
        window,
        text="با احترام و کلی مهر ❤️\nاز طرف بابا پیام",
        font=("Tahoma", 12, "bold")
    ).pack(pady=8)


# کادر آمار
left_frame = tk.LabelFrame(root, text="آمار", font=("Tahoma", 9))
left_frame.place(x=8, y=15, width=255, height=304)


# دکمه‌های آمار
tk.Button(left_frame, text="آمار کل", command=show_total).place(
    x=55, y=35, width=140, height=30
)

tk.Button(left_frame, text="میانگین", command=show_average).place(
    x=55, y=75, width=140, height=30
)

tk.Button(left_frame, text="ترین‌ها", command=show_best).place(
    x=55, y=115, width=140, height=30
)

tk.Button(left_frame, text="نمودار قد", command=height_chart).place(
    x=55, y=155, width=140, height=30
)

tk.Button(left_frame, text="نمودار وزن", command=weight_chart).place(
    x=55, y=195, width=140, height=30
)


# کادر اطلاعات دانش‌آموز
right_frame = tk.LabelFrame(
    root,
    text="اطلاعات دانش آموزان",
    font=("Tahoma", 9)
)

right_frame.place(x=271, y=15, width=463, height=325)


# فیلدهای فرم
fields = [
    ("کد دانش‌آموزی", "code"),
    ("نام", "name"),
    ("نام خانوادگی", "family"),
    ("جنسیت", "gender"),
    ("تاریخ تولد", "birth"),
    ("قد", "height"),
    ("وزن", "weight"),
    ("شماره تماس", "phone")
]

entries = {}

for i, (label_text, key) in enumerate(fields):
    label = tk.Label(
        right_frame,
        text=label_text,
        font=("Tahoma", 9),
        anchor="e"
    )

    label.place(x=340, y=12 + i * 31, width=90, height=22)

    entry = tk.Entry(
        right_frame,
        font=("Tahoma", 9),
        justify="right"
    )

    entry.place(x=112, y=12 + i * 31, width=154, height=22)
    entries[key] = entry


# دکمه‌های ثبت و ویرایش و ...
tk.Button(right_frame, text="پاک کردن فرم", command=clear_form).place(
    x=20, y=270, width=100, height=27
)

tk.Button(right_frame, text="حذف", command=delete_student).place(
    x=130, y=270, width=100, height=27
)

tk.Button(right_frame, text="ویرایش", command=edit_student).place(
    x=240, y=270, width=100, height=27
)

tk.Button(right_frame, text="ثبت", command=add_student).place(
    x=350, y=270, width=100, height=27
)


# کادر سرچ
search_frame = tk.LabelFrame(root, text="جست و جو", font=("Tahoma", 9))
search_frame.place(x=8, y=345, width=719, height=52)

search_entry = tk.Entry(search_frame, justify="right")
search_entry.place(x=485, y=1, width=220, height=25)

tk.Button(
    search_frame,
    text="جست‌وجو",
    command=search_student
).place(x=395, y=1, width=75, height=25)

tk.Button(
    search_frame,
    text="نمایش همه",
    command=show_all
).place(x=305, y=1, width=80, height=25)


button_about = tk.Button(
    root,
    text="درباره پروژه",
    command=about
)
button_about.place(x=95, y=275)


# جدول پایین
table_frame = tk.Frame(root)
table_frame.place(x=7, y=415, width=728, height=200)

table = ttk.Treeview(
    table_frame,
    columns=columns,
    show="headings",
    displaycolumns=tuple(reversed(columns))
)

for column in columns:
    table.heading(column, text=headers[column])
    table.column(column, width=90, anchor="center")

table.column("code", width=55)
table.column("name", width=90)
table.column("family", width=100)
table.column("gender", width=75)
table.column("birth", width=95)
table.column("height", width=75)
table.column("weight", width=75)
table.column("phone", width=110)

table.pack(fill="both", expand=True)
table.bind("<<TreeviewSelect>>", select_student)


# بارگذاری اطلاعات
load_students()
show_students()


# نمایش مسیر فایل CSV
print("مسیر فایل اطلاعات:", file_name)


# اجرای برنامه
root.mainloop()
get_ipython().run_line_magic('save', 'kar.py 1-')
