import customtkinter as CTk
from workplace import Worker, Workplace


class WorkplaceApp(CTk.CTk):

    def __init__(self):
        super().__init__()

        self.title('Workplace App')
        self.geometry('1000x500')

        self.options: dict[str:Workplace] = {'None':None}

        settings_frame: CTk.CTkFrame = CTk.CTkFrame(
            master=self,
            height=35,
            fg_color='transparent'
        )
        settings_frame.pack(side='top', fill='x')

        drop_down: CTk.CTkOptionMenu = CTk.CTkOptionMenu(
            settings_frame,
            corner_radius=15,
            height=35,
            fg_color='light grey',
            text_color='black',
            button_color='grey',
            button_hover_color='dark grey',
            anchor='center',
            command= self.pick_option,
            values=list(self.options.keys()) + ['New']
        )
        drop_down.pack(fill='both')

        main_frame: CTk.CTkFrame = CTk.CTkFrame(
            master=self
        )
        main_frame.pack(side='top', fill='both', expand=True)

        

    def pick_option(self, option):
        match option:
            case 'New':
                print('make  new workplace')


if __name__ == '__main__':
    app: WorkplaceApp = WorkplaceApp()

    app.mainloop()