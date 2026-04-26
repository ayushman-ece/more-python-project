class Employer:
    def __init__(self):
        self.name ="Harry"
        self.__name ="Harry2"
        self._name ="Harry3"

a = Employer()
print(a.name)
print(a._Employer__name)
print(a._name)