from controller.service_exception import ServiceException
from domain.validators.validation_exception import ValidationException
from repository.repository_exception import RepositoryException


class UI:
    """
    Console-based user interface for the Catalog application.
    Uses command dispatch tables to route user input to service operations.
    """

    def __init__(self, student_service, discipline_service, grade_service):
        """
        Initializes a UI object.
        :param student_service: StudentService, service for student operations
        :param discipline_service: DisciplineService, service for discipline operations
        :param grade_service: GradeService, service for grade operations and reports
        """
        self.__student_service = student_service
        self.__discipline_service = discipline_service
        self.__grade_service = grade_service

    def read_type(self, prompt, expected_type):
        """
        Reads a value from standard input and converts it to the specified type.
        Repeats until a valid value is entered.
        :param prompt: str, message displayed before reading input
        :param expected_type: type, target data type (e.g., int, float, str)
        :return: the input value converted to expected_type
        """
        while True:
            data = input(prompt)
            try:
                return expected_type(data)
            except ValueError:
                print("Invalid input!")

    def __run_menu(self, title, options, commands, exit_cmd):
        """
        Generic submenu loop that displays options, reads commands, and handles exceptions.
        :param title: str, menu header title
        :param options: list[str], menu option lines to display
        :param commands: dict[int, callable], mapping of command numbers to handler methods
        :param exit_cmd: int, command number that exits the current menu
        :return: None
        """
        while True:
            print(f"\n{title}")
            for line in options:
                print(line)
            command = self.read_type("Give command: ", int)
            if command == exit_cmd:
                break
            handler = commands.get(command)
            if handler is None:
                print("Invalid command!")
                continue
            try:
                handler()
            except (ValidationException, RepositoryException, ServiceException) as err:
                print(err.get_message())

    def start(self):
        """
        Runs the main application menu loop.
        :return: None
        """
        options = [
            "1. Student options",
            "2. Discipline options",
            "3. Grade options",
            "4. Statistics",
            "5. Exit"
        ]
        commands = {
            1: self.__start_students,
            2: self.__start_disciplines,
            3: self.__start_grades,
            4: self.__start_statistics
        }
        self.__run_menu("Catalog app", options, commands, exit_cmd=5)
        print("Hasta la vista!")

    # --- Student menu ---

    def __start_students(self):
        """
        Runs the student management submenu.
        :return: None
        """
        options = [
            "1. Add student",
            "2. Update student",
            "3. Delete student",
            "4. Search student with ID",
            "5. Exit",
            "6. Generate x students",
            "7. Print all students"
        ]
        commands = {
            1: self.__ui_add_student,
            2: self.__ui_update_student,
            3: self.__ui_delete_student,
            4: self.__ui_search_student,
            6: self.__ui_generate_students,
            7: self.__ui_print_students
        }
        self.__run_menu("Student options:", options, commands, exit_cmd=5)

    def __ui_add_student(self):
        """Prompts for student details and adds a new student."""
        student_id = self.read_type("ID: ", int)
        name = self.read_type("Name: ", str)
        self.__student_service.add_student(student_id, name)
        print("Added successfully!")

    def __ui_update_student(self):
        """Prompts for student ID and new name, then updates the student."""
        student_id = self.read_type("ID: ", int)
        name = self.read_type("Name: ", str)
        self.__student_service.update_student(student_id, name)
        print("Updated successfully!")

    def __ui_delete_student(self):
        """Prompts for student ID and deletes the student and their grades."""
        student_id = self.read_type("ID: ", int)
        self.__student_service.delete_student(student_id)
        print("Deleted successfully!")

    def __ui_search_student(self):
        """Prompts for student ID and displays the matching student."""
        student_id = self.read_type("ID: ", int)
        print(self.__student_service.find_student(student_id))

    def __ui_generate_students(self):
        """Prompts for a count and generates random students."""
        count = self.read_type("Number: ", int)
        self.__student_service.generate_students(count)
        print("Generated successfully!")

    def __ui_print_students(self):
        """Prints all registered students."""
        students = self.__student_service.get_all_students()
        if not students:
            print("No students exist!")
            return
        for student in students:
            print(student)

    # --- Discipline menu ---

    def __start_disciplines(self):
        """
        Runs the discipline management submenu.
        :return: None
        """
        options = [
            "1. Add discipline",
            "2. Update discipline",
            "3. Delete discipline",
            "4. Search discipline with ID",
            "5. Exit",
            "6. Print all disciplines"
        ]
        commands = {
            1: self.__ui_add_discipline,
            2: self.__ui_update_discipline,
            3: self.__ui_delete_discipline,
            4: self.__ui_search_discipline,
            6: self.__ui_print_disciplines
        }
        self.__run_menu("Discipline options:", options, commands, exit_cmd=5)

    def __ui_add_discipline(self):
        """Prompts for discipline details and adds a new discipline."""
        discipline_id = self.read_type("ID: ", int)
        name = self.read_type("Name: ", str)
        teacher = self.read_type("Teacher: ", str)
        self.__discipline_service.add_discipline(discipline_id, name, teacher)
        print("Added successfully!")

    def __ui_update_discipline(self):
        """Prompts for discipline ID and updated details, then updates the discipline."""
        discipline_id = self.read_type("ID: ", int)
        name = self.read_type("Name: ", str)
        teacher = self.read_type("Teacher: ", str)
        self.__discipline_service.update_discipline(discipline_id, name, teacher)
        print("Updated successfully!")

    def __ui_delete_discipline(self):
        """Prompts for discipline ID and deletes the discipline and its grades."""
        discipline_id = self.read_type("ID: ", int)
        self.__discipline_service.delete_discipline(discipline_id)
        print("Deleted successfully!")

    def __ui_search_discipline(self):
        """Prompts for discipline ID and displays the matching discipline."""
        discipline_id = self.read_type("ID: ", int)
        print(self.__discipline_service.find_discipline(discipline_id))

    def __ui_print_disciplines(self):
        """Prints all registered disciplines."""
        disciplines = self.__discipline_service.get_all_disciplines()
        if not disciplines:
            print("No disciplines exist!")
            return
        for discipline in disciplines:
            print(discipline)

    # --- Grade menu ---

    def __start_grades(self):
        """
        Runs the grade management submenu.
        :return: None
        """
        options = [
            "1. Add grade",
            "2. Search grade with ID",
            "3. Print all grades",
            "4. Exit"
        ]
        commands = {
            1: self.__ui_add_grade,
            2: self.__ui_search_grade,
            3: self.__ui_print_grades
        }
        self.__run_menu("Grade options:", options, commands, exit_cmd=4)

    def __ui_add_grade(self):
        """Prompts for grade details and adds a new grade."""
        grade_id = self.read_type("ID grade: ", int)
        student_id = self.read_type("ID Student: ", int)
        discipline_id = self.read_type("ID Discipline: ", int)
        value = self.read_type("Grade: ", float)
        self.__grade_service.add_grade(grade_id, student_id, discipline_id, value)
        print("Grade added successfully!")

    def __ui_search_grade(self):
        """Prompts for grade ID and displays the matching grade."""
        grade_id = self.read_type("ID: ", int)
        print(self.__grade_service.find_grade(grade_id))

    def __ui_print_grades(self):
        """Prints all registered grades."""
        grades = self.__grade_service.get_all_grades()
        if not grades:
            print("No grades found!")
            return
        for grade in grades:
            print(grade)

    # --- Statistics menu ---

    def __start_statistics(self):
        """
        Runs the reports and statistics submenu.
        :return: None
        """
        options = [
            "1. All students and their grades in one discipline",
            "2. First 20% students by their average grade",
            "3. All students with their average grade over 5.00",
            "4. Exit",
            "5. All grades ordered by student's name and discipline's name"
        ]
        commands = {
            1: self.__ui_grades_for_discipline,
            2: self.__ui_top_20_percent,
            3: self.__ui_averages_over_5,
            5: self.__ui_sorted_grades
        }
        self.__run_menu("Statistics options:", options, commands, exit_cmd=4)

    def __ui_grades_for_discipline(self):
        """Prompts for discipline ID and prints all student grades for that discipline."""
        discipline_id = self.read_type("ID Discipline: ", int)
        grades = self.__grade_service.get_grades_for_discipline(discipline_id)
        for grade in grades:
            print(f"Student: {grade.get_student().get_name()} - Grade: {grade.get_value()}")

    def __ui_top_20_percent(self):
        """Prints the top 20% students ranked by their overall average grade."""
        leaders = self.__grade_service.get_top_20_percent_students()
        for leader in leaders:
            print(leader)

    def __ui_averages_over_5(self):
        """Prints all students whose overall average grade is at least 5.00."""
        leaders = self.__grade_service.get_students_average_over_5()
        for leader in leaders:
            print(leader)

    def __ui_sorted_grades(self):
        """Prints all grades sorted by student name and discipline name."""
        grades = self.__grade_service.sort_grades()
        if not grades:
            print("No grades found!")
            return
        for grade in grades:
            print(
                f"ID: {grade.get_id()} | Student: {grade.get_student().get_name()} | "
                f"Discipline: {grade.get_discipline().get_name()} | Grade: {grade.get_value()}"
            )