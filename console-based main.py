from datetime import date


class Worker:

    def __init__(self, *args, **kwargs):
        self.name: str = kwargs.get('name')
        self.job: str = kwargs.get('job')
        self.last_worked: date = kwargs.get('last_worked')

    def __str__(self):
        return f'{self.name}: {self.job}'


class Workplace:

    def __init__(self, *args, **kwargs):
        self.name: str = kwargs['name']
        self.workers: list[Worker] = []

    def add_worker(self, worker: Worker):
        self.workers.append(worker)

    def __str__(self):
        workers_str = [worker.__str__() for worker in self.workers]
        return f'{self.name}\nWorkers: {"".join(workers_str)}'
    
    def __repr__(self):
        return f'Workplace Class: name={self.name}'


if __name__ == '__main__':
    workplace1 = Workplace(name='McDonalds')

    jon = Worker(name='Jon David',job='Cashier')
    workplace1.add_worker(jon)

    print(workplace1)