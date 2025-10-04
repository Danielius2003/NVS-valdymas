class Invoice_User:
    def __init__(self, nr=None, name=None, price=None, sum_in_words=None, invoice_nr=None, for_what=None, email=None):
        self.nr = nr
        self.name = name
        self.price = price
        self.sum_in_words = sum_in_words
        self.invoice_nr = invoice_nr
        self.for_what = for_what
        self.email = email