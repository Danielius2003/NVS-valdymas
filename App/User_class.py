class User:
    def __init__(self,  nr=None, date=None, name=None, code=None, invoice_nr=None, parents_name=None, program=None,  price4=None, price4_in_words=None, price5=None, price5_in_words=None, price7=None, price7_in_words=None, supplier=None, student_guardian=None, email=None):
        self.nr = nr
        self.date = date
        self.name = name
        self.code = code
        self.invoice_nr = invoice_nr
        self.parents_name = parents_name
        self.program = program
        self.price4 = price4
        self.price4_in_words = price4_in_words
        self.price5 = price5
        self.price5_in_words = price5_in_words
        self.price7 = price7
        self.price7_in_words = price7_in_words
        self.supplier = supplier
        self.student_guardian = student_guardian
        self.email = email