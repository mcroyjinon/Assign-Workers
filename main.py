

class Worker:

    def __init__(self, *args, **kwargs):
        self.name = kwargs.get('name')
        self.job = kwargs.get('job')

    def __str__(self):
        return f'{self.name}: {self.job}'


class Workplace:

    def __init__(self, *args, **kwargs):
        self.name = kwargs['name']

    def __str__(self):
        return self.name
    
    def __repr__(self):
        return f'Workplace Class: name={self.name}'


if __name__ == '__main__':
    workplace1 = Workplace(name='McDonalds')

    