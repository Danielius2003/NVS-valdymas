class User:
    def __init__(self, date=None, nr=None, name_code=None, parents_name=None, program=None,  price4=None, price4_in_words=None, price5=None, price5_in_words=None, price7=None, price7_in_words=None, supplier=None, sign=None, student_guardian=None, email=None):
        self.date = date
        self.nr = nr
        self.name_code = name_code
        self.parents_name = parents_name
        self.program = program
        self.price4 = price4
        self.price4_in_words = price4_in_words
        self.price5 = price5
        self.price5_in_words = price5_in_words
        self.price7 = price7
        self.price7_in_words = price7_in_words
        self.supplier = supplier
        self.sign = sign
        self.student_guardian = student_guardian
        self.email = email