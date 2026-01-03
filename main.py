import json

users = []
books = []
loans = []


def load_data():
    global users, books, loans

    with open("users.json", "r", encoding="utf-8") as f:
        users = json.load(f)

    with open("books.json", "r", encoding="utf-8") as f:
        books = json.load(f)

    with open("loans.json", "r", encoding="utf-8") as f:
        loans = json.load(f)


def save_data():
    with open("users.json", "w", encoding="utf-8") as f:
        json.dump(users, f, ensure_ascii=False, indent=4)

    with open("books.json", "w", encoding="utf-8") as f:
        json.dump(books, f, ensure_ascii=False, indent=4)

    with open("loans.json", "w", encoding="utf-8") as f:
        json.dump(loans, f, ensure_ascii=False, indent=4)


def search_book():
    keyword = input("عنوان یا نویسنده کتاب را وارد کنید: ")

    found = False
    for book in books:
        if keyword.lower() in book["عنوان"].lower() or keyword.lower() in book["نویسنده"].lower():
            print(book["عنوان"], "-", book["نویسنده"], "| موجود:", book["تعداد نسخه های موجود"])
            found = True

    if not found:
        print("سند پیدا نشد.")


def request_loan(user):
    title = input("عنوان کتاب را وارد کنید: ")

    for book in books:
        if book["عنوان"] == title:
            if book["تعداد نسخه های موجود"] > 0:
                loans.append({
                    "نام کاربری": user["نام کاربری"],
                    "عنوان کتاب": title,
                    "تاریخ": "امروز",
                    "status": "pending"
                })
                save_data()
                print("درخواست امانت ثبت شد.")
                return
            else:
                print("کتاب موجود نیست.")
                return

    print("سند پیدا نشد.")


def show_my_loans(user):
    has = False
    for loan in loans:
        if loan["نام کاربری"] == user["نام کاربری"]:
            print(loan["عنوان کتاب"], "-", loan["status"])
            has = True
    if not has:
        print("امانت ندارید.")


def request_renew(user):
    title = input("نام کتاب: ")

    for loan in loans:
        if loan["username"] == user["username"] and loan["book_title"] == title and loan["status"] == "approved":
            loan["status"] = "renew_pending"
            save_data()
            print("درخواست تمدید ثبت شد.")
            return

    print("امانتی یافت نشد.")


def request_return(user):
    title = input("نام کتاب: ")

    for loan in loans:
        if loan["username"] == user["username"] and loan["book_title"] == title and loan["status"] == "approved":
            loan["status"] = "return_pending"
            save_data()
            print("درخواست بازگشت ثبت شد.")
            return

    print("امانتی یافت نشد.")


def member_menu(user):
    while True:
        print("\n--- منوی عضو ---")
        print("1. جستجوی کتاب")
        print("2. درخواست امانت")
        print("3. امانت‌های من")
        print("4. درخواست تمدید")
        print("5. درخواست بازگشت")
        print("6. خروج")

        choice = input("انتخاب کنید: ")

        if choice == "1":
            search_book()
        elif choice == "2":
            request_loan(user)
        elif choice == "3":
            show_my_loans(user)
        elif choice == "4":
            request_renew(user)
        elif choice == "5":
            request_return(user)
        elif choice == "6":
            break
        else:
            print("انتخاب نامعتبر است")


def add_book():
    title = input("عنوان: ")
    author = input("نویسنده: ")
    category = input("موضوع: ")
    count = int(input("تعداد کل: "))

    books.append({
        "عنوان": title,
        "نویسنده": author,
        "موضوع": category,
        "تعداد": count,
        "تعداد نسخه های موجود": count
    })

    save_data()
    print("سند اضافه شد.")


def edit_book():
    title = input("عنوان کتاب را وارد کنید: ")

    for book in books:
        if book["عنوان"] == title:
            new_author = input("نویسنده: ")
            new_category = input("موضوع: ")
            new_total = int(input("تعداد کل: "))

            book["نویسنده: "] = new_author
            book["موضوع: "] = new_category
            book["تعداد کل: "] = new_total
            book["تعداد نسخه های موجود"] = new_total

            save_data()
            print("سند بروز شد.")
            return

    print("سند پیدا نشد.")


def delete_book():
    title = input("عنوان کتاب را وارد کنید: ")

    for book in books:
        if book["عنوان"] == title:
            books.remove(book)
            save_data()
            print("سند حذف شد.")
            return

    print("سند پیدا نشد.")


def review_loans():
    for loan in loans:
        if loan["status"] in ["pending", "renew_pending", "return_pending"]:
            print("\nUser:", loan["username"])
            print("Book:", loan["book_title"])
            print("Status:", loan["status"])

            choice = input("Approve (a) / Reject (r): ")

            if choice == "a":
                if loan["status"] == "pending":
                    loan["status"] = "approved"
                    for book in books:
                        if book["title"] == loan["book_title"]:
                            book["available_count"] -= 1

                elif loan["status"] == "renew_pending":
                    loan["status"] = "approved"

                elif loan["status"] == "return_pending":
                    loan["status"] = "returned"
                    for book in books:
                        if book["title"] == loan["book_title"]:
                            book["available_count"] += 1

                save_data()
                print("Approved.")

            elif choice == "r":
                loan["status"] = "rejected"
                save_data()
                print("Rejected.")


def librarian_menu(user):
    while True:
        print("\nمنوی کتابدار")
        print("1. سند جدید")
        print("2. ویرایش سند")
        print("3. حذف سند")
        print("4. مشاهده و مدیریت درخواست ها")
        print("5. خروج")

        choice = input("یک گزینه را انتخاب کنید: ")

        if choice == "1":
            add_book()
        elif choice == "2":
            edit_book()
        elif choice == "3":
            delete_book()
        elif choice == "4":
            review_loans()
        elif choice == "5":
            break
        else:
            print("انتخاب اشتباه")


def add_user():
    username = input("نام کاربری: ")
    password = input("رمز: ")
    full_name = input("نام و نام خانوادگی: ")
    role = input("Role (admin/librarian/member): ")

    users.append({
        "نام کاربری": username,
        "رمز": password,
        "نام و نام خانوادگی": full_name,
        "role": role
    })

    save_data()
    print("کاربر اضافه شد")


def delete_user():
    username = input("نام کاربری را وارد کنید: ")

    for user in users:
        if user["نام کاربری"] == username:
            users.remove(user)
            save_data()
            print("کاربر حذف شد")
            return

    print("کاربری پیدا نشد")


def show_reports():
    print("\n--- گزارش سیستم ---")

    print("تعداد کل کاربران:", len(users))
    print("تعداد کل کتاب‌ها:", len(books))
    print("تعداد کل امانت‌ها:", len(loans))

    popular = {}
    for loan in loans:
        title = loan["book_title"]
        popular[title] = popular.get(title, 0) + 1

    if popular:
        most = max(popular, key=popular.get)
        print("محبوب‌ترین کتاب:", most)


def admin_menu(user):
    while True:
        print("\n--- منوی مدیر سیستم ---")
        print("1. افزودن کاربر")
        print("2. حذف کاربر")
        print("3. گزارش‌ها")
        print("4. خروج")

        choice = input("انتخاب کنید: ")

        if choice == "1":
            add_user()
        elif choice == "2":
            delete_user()
        elif choice == "3":
            show_reports()
        elif choice == "4":
            break
        else:
            print("انتخاب نامعتبر")


def login():
    username = input("نام کاربری: ")
    password = input("رمز: ")

    for user in users:
        if user["نام کاربری"] == username and user["رمز"] == password:
            print(f"خوش آمدید {user['نام و نام خانوادگی']}")

            if user["role"] == "member":
                member_menu(user)
            elif user["role"] == "librarian":
                librarian_menu(user)
            elif user["role"] == "admin":
                admin_menu(user)

            return

    print("نام کاربری یا رمز اشتباه است")


def main_menu():
    while True:
        print("سیستم مدیریت کتابخانه")
        print("1. ورود")
        print("2. خروج")

        choice = input()

        if choice == "1":
            login()
        elif choice == "2":
            print("از برنامه خارج شدید.")
            break
        else:
            print("انتخاب اشتباه")


def main():
    load_data()
    main_menu()


main()
