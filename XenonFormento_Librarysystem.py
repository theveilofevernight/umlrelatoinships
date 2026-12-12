class Publication:
    def __init__(self, title, author):
        self.title = title
        self.author = author

    def display_info(self):
        print(f"Title: {self.title}, Author: {self.author}")

class Book(Publication):
    def __init__(self, title, author, pages):
        super().__init__(title, author)
        self.__pages = pages
        if self.__pages <= 0:
            raise ValueError("Number of pages cannot be negative.")

    def set_pages(self, pages):
        if pages < 0:
            raise ValueError("Number of pages cannot be negative or zero.")
        elif pages == 0:
            print("Number of pages cannot be zero.")
        else:
            self.__pages = pages

    def get_pages(self):
        print(self.__pages)

    def display_info(self):
        print(f"Book Title: {self.title}, Author: {self.author}")

class Magazine(Publication):
    def __init__(self, title, author, issue_number):
        super().__init__(title, author)
        self.__issue_number = issue_number
        if self.__issue_number <= 0:
            raise ValueError("Issue number cannot be negative.")

    def set_issue_number(self, issue_number):
        if issue_number < 0:
            raise ValueError("Issue number cannot be negative.")
        elif issue_number == 0:
            print("Issue number cannot be zero.")
        else:
            self.__issue_number = issue_number

    def get_issue_number(self):
        print(self.__issue_number)

    def display_info(self):
        print(f"Magazine Title: {self.title}, Author: {self.author}")

pub1 = Publication("end= of the world", "Rodion Dostoevsky")
book1 = Book("1984", "George Orwell", 328)
magazine1 = Magazine("National Geographic", "Various Authors", 12)

print("\n" + "="*50)
print("Publication Information:")
pub1.display_info()
print("\n" + "="*50)
print("Book Information:")
book1.display_info()
book1.set_pages(50)  # Attempt to set negative pages
book1.get_pages()
print("\n" + "="*50)
print("Magazine Information:")
magazine1.display_info()
magazine1.set_issue_number(15)
magazine1.get_issue_number()