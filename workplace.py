from datetime import date


class Worker:

    def __init__(self, *args, **kwargs):
        self.name: str = kwargs.get('name')
        self.jobs: list[str] = []
        self.last_worked: date = kwargs.get('last_worked')

    def __str__(self) -> str:
        return f'{self.name}: {"".join(self.jobs)}'
    
    def add_job(self, job: str) -> None:
        self.jobs.append(job)


class Workplace:

    def __init__(self, *args, **kwargs):
        self.name: str = kwargs['name']
        self.workers: list[Worker] = []
        self.jobs: dict[str:list[Worker]] = {}
        self.job_workers_shift: dict[str:int] = {}
        self.open_days = []

    def add_worker(self, worker: Worker, job: str) -> None:
        self.workers.append(worker)
        worker.add_job(job)
        try:
            self.jobs[job].append(worker)
        except KeyError as e:
            print(f'{job.capitalize()} Job was not found')

    def add_job(self, job: str, shift_workers: int) -> None:
        self.jobs[job] = []
        self.job_workers_shift[job] = shift_workers

    def set_schedule(self, *days: str) -> None:
        self.open_days: list[str] = days

    def __str__(self) -> str:
        workers_str = [worker.__str__() for worker in self.workers]
        return f'{self.name}\nOpen On {"".join(self.open_days)}\nJobs: {"".join(self.jobs.keys())}\nWorkers: {"".join(workers_str)}'


if __name__ == '__main__':
    weekend_store: Workplace = Workplace(name='Weekend')
    weekend_store.add_job('Male Guard', 1)

    dave = Worker(name='Dave')

    weekend_store.add_worker(dave, 'Male Guard')
    

    print(weekend_store)
