class Arithmetic:

    # To assign a single value, add =None after the extra parameter

    def __init__(self, operand1=None, operand2=None):
        self._operand1 = operand1
        self._operand2 = operand2

    def add(self):
        return self._operand1 + self._operand2

    def subtract(self):
        return self._operand1 - self._operand2

    def multiply(self):
        return self._operand1 * self._operand2

    def division(self):
        return self._operand1 / self._operand2

    # PYTHONIC WAY
    @property
    def operand1(self):
        return self._operand1

    @operand1.setter
    def operand1(self, operand1):
        self._operand1 = operand1

    @property
    def operand2(self):
        return self._operand2

    @operand2.setter
    def operand2(self, operand2):
        self._operand2 = operand2

if __name__ == '__main__':

    arithmetic1 = Arithmetic(5, 7)
    print(f'Value operand1: {arithmetic1.operand1}')
    print(f'Value operand2: {arithmetic1.operand2}')

    print(arithmetic1.add())
    print(arithmetic1.subtract())
    # print(arithmetic1.multiply())
    # print(arithmetic1.division())

    #Modifying values
    arithmetic1.operand1 = 9
    arithmetic1.operand2 = 15
    print(f'Value operand1: {arithmetic1.operand1}')
    print(f'Value operand2: {arithmetic1.operand2}')
    print(arithmetic1.add())
    print(arithmetic1.subtract())


    arithmetic2 = Arithmetic(12,16)
    print(f'Value operand2: {arithmetic2.operand1}')
    print(f'Value operand2: {arithmetic2.operand2}')

    print(arithmetic2.add())
    print(arithmetic2.subtract())
    # print(arithmetic2.multiply())
    # print(arithmetic2.division())

    arithmetic3 = Arithmetic(7)
    arithmetic3._operand2 = 9
    print(arithmetic3.add())