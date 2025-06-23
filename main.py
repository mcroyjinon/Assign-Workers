import customtkinter as CTk
from workplace import Worker, Workplace

class WorkplaceApp(CTk.CTk):

    def __init__(self):
        super().__init__()

        self.title('Workplace App')


if __name__ == '__main__':
    app: WorkplaceApp = WorkplaceApp()

    app.mainloop()