class Student:
    __last_name: str
    __first_name: str

    def __init__(self, last_name='', first_name=''):
        self.__last_name = last_name
        self.__first_name = first_name

        print('The student is created 1')

    @property
    def fullname(self):
        return f'{self.__last_name} {self.__first_name}'
    
    @property
    def lastname(self):
        return self.__last_name

    @lastname.setter
    def lastname(self, v):
        if len(v) < 2: raise ValueError()
        self.__last_name = v

    def sayhello(self: "Student"):
        print(f'Hello my name is {self.__last_name} {self.__first_name}')

    def __str__(self):
        return self.fullname