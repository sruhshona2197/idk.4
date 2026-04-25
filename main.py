# 2
class Password:
    def __init__(self, password):
        self.password = password

    def check_strength(self):
        if len(self.password) < 6:
            return "Zaif parol"
        else:
            return "Kuchli parol"

    def change(self, new_password):
        self.password = new_password
        return "Parol o‘zgartirildi"

p = Password("12345")
print(p.check_strength()) 

print(p.change("12345678"))

print(p.check_strength())
