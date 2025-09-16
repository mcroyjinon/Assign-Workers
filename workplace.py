from datetime import date
import sys


class Worker:

    def __init__(self, name, *args, **kwargs):
        self.name: str = name
        self.jobs: list[str] = []
        self.last_worked: date = kwargs.get('last_worked')

    def __str__(self) -> str:
        return f'{self.name}: {"".join(self.jobs)}'
    
    def add_job(self, job: str) -> None:
        self.jobs.append(job)


class Job:

    def __init__(self, name, worker_max, *args, **kwargs) -> None:
        self.name: str = name
        self.worker_max: int = worker_max or sys.maxsize
        self.workers: dict[str:Worker] = dict()
        self.desc = kwargs.get('desc')

    def add_worker(self, worker: Worker) -> None:
        if len(self.workers) >= self.worker_max: return print('Job is full.')
        self.workers[worker.name] = worker


class Workplace:

    def __str__(self) -> str:
        pass

    def __init__(self, name, *args, **kwargs):
        self.name: str = name
        self.jobs: dict[str:Job] = {}
        self.open_days = kwargs.get('schedule') or []
        self.desc = kwargs.get('desc')

    def add_job(self, job: Job) -> None:
        self.jobs[job.name] = job

    def set_schedule(self, days: list[str]) -> None:
        self.open_days: list[str] = days


if __name__ == '__main__':
   pass