import customtkinter as ctk


class LauncherApp(ctk.CTk):
    def init(self):
        super().init()

        self.title("OFFICE Launcher")
        self.geometry("1100x700")
        self.minsize(900, 600)

        ctk.set_appearance_mode("dark")
        self.configure(fg_color="#101010")

        side = ctk.CTkFrame(
            self, width=220, corner_radius=0, fg_color="#171717"
        )
        side.pack(side="left", fill="y")
        side.pack_propagate(False)

        ctk.CTkLabel(
            side,
            text="OFFICE",
            font=("Arial", 30, "bold"),
            text_color="#B3262D"
        ).pack(anchor="w", padx=24, pady=(32, 4))

        ctk.CTkLabel(
            side,
            text="LAUNCHER",
            font=("Arial", 12, "bold"),
            text_color="#777777"
        ).pack(anchor="w", padx=27, pady=(0, 35))

        self.content = ctk.CTkFrame(
            self, corner_radius=0, fg_color="#101010"
        )
        self.content.pack(side="right", fill="both", expand=True)

        for name in (
            "Главная",
            "Версии",
            "Проверка файлов",
            "Настройки",
            "Журнал"
        ):
            ctk.CTkButton(
                side,
                text=name,
                anchor="w",
                height=42,
                fg_color="transparent",
                hover_color="#292929",
                command=lambda n=name: self.show_page(n)
            ).pack(fill="x", padx=14, pady=3)

        self.show_page("Главная")

    def show_page(self, name):
        for w in self.content.winfo_children():
            w.destroy()

        ctk.CTkLabel(
            self.content,
            text=name,
            font=("Arial", 30, "bold"),
            text_color="#EEEEEE"
        ).pack(anchor="w", padx=42, pady=(42, 12))

        ctk.CTkLabel(
            self.content,
            text="Этап 1: базовая структура лаунчера создана.\n"
                 "Подключение игровых сборок появится на следующих этапах.",
            justify="left",
            font=("Arial", 15),
            text_color="#A7A7A7"
        ).pack(anchor="w", padx=44, pady=18)

        if name == "Главная":
            ctk.CTkButton(
                self.content,
                text="PLAY",
                width=220,
                height=58,
                fg_color="#8E2027",
                hover_color="#AA2932",
                font=("Arial", 20, "bold"),
                command=self.not_ready
            ).pack(anchor="w", padx=44, pady=24)

    def not_ready(self):
        win = ctk.CTkToplevel(self)
        win.title("OFFICE Launcher")
        win.geometry("380x150")

        ctk.CTkLabel(
            win,
            text="Игровая сборка ещё не подключена.\n"
                 "Это будет сделано на этапе 3.",
            font=("Arial", 14)
        ).pack(expand=True, padx=20, pady=20)
