

class Workplace:

    def __init__(self, *args, **kwargs):
        self.name = kwargs['name']

    def __str__(self):
        return self.name
    
    def __repr__(self):
        return f'Workplace Class: name={self.name}'


if __name__ == '__main__':
    workplace1 = Workplace(name='McDonalds')

    