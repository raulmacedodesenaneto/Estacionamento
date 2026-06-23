import tkinter as tk
from tkinter import ttk, messagebox

class Estacionamento:
    def __init__(self, andares=3):
        self.andares = {f"Andar {i+1}": [] for i in range(andares)}

    def adicionar_carro(self, placa, marca, cor, andar):
        if andar not in self.andares:
            raise ValueError(f"Andar inválido: {andar}")
        self.andares[andar].append({"placa": placa, "marca": marca, "cor": cor})

    def listar_carros(self):
        return self.andares

    def total_carros(self):
        return sum(len(carros) for carros in self.andares.values())

class EstacionamentoApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Estacionamento - 3 Andares")
        self.estacionamento = Estacionamento(andares=3)

        self._build_ui()

    def _build_ui(self):
        self.root.geometry("780x520")
        self.root.minsize(780, 520)

        style = ttk.Style(self.root)
        style.theme_use("clam")
        style.configure("Header.TLabel", font=(None, 20, "bold"), foreground="#2C3E50")
        style.configure("SubHeader.TLabel", font=(None, 11), foreground="#5D6D7E")
        style.configure("Section.TLabelframe", padding=14)
        style.configure("Section.TLabelframe.Label", font=(None, 12, "bold"))
        style.configure("Accent.TButton", font=(None, 10, "bold"), foreground="#ffffff", background="#2874A6")
        style.map("Accent.TButton", background=[("active", "#1F618D")])
        style.configure("Secondary.TButton", font=(None, 10), foreground="#ffffff", background="#7DCEA0")
        style.map("Secondary.TButton", background=[("active", "#52BE80")])
        style.configure("Info.TLabel", font=(None, 11), foreground="#2C3E50")
        style.configure("Hint.TLabel", font=(None, 10), foreground="#7F8C8D")

        main_frame = ttk.Frame(self.root, padding=18)
        main_frame.grid(row=0, column=0, sticky="NSEW")

        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(0, weight=0)
        main_frame.columnconfigure(1, weight=1)
        main_frame.rowconfigure(1, weight=1)

        header_frame = ttk.Frame(main_frame)
        header_frame.grid(row=0, column=0, columnspan=2, sticky="EW")
        header_frame.columnconfigure(0, weight=1)

        ttk.Label(header_frame, text="Estacionamento Inteligente", style="Header.TLabel").grid(row=0, column=0, sticky="W")
        ttk.Label(header_frame, text="Preencha os dados do carro e clique em Adicionar.", style="SubHeader.TLabel").grid(row=1, column=0, sticky="W", pady=(4, 0))

        form_frame = ttk.Labelframe(main_frame, text="Registrar carro", style="Section.TLabelframe")
        form_frame.grid(row=1, column=0, sticky="NSEW", padx=(0, 12), pady=(12, 0))
        form_frame.columnconfigure(1, weight=1)

        ttk.Label(form_frame, text="Placa do carro", style="Info.TLabel").grid(row=0, column=0, sticky="W")
        self.placa_entry = ttk.Entry(form_frame)
        self.placa_entry.grid(row=0, column=1, sticky="EW", padx=(10, 0))

        ttk.Label(form_frame, text="Marca", style="Info.TLabel").grid(row=1, column=0, sticky="W", pady=(10, 0))
        self.marca_entry = ttk.Entry(form_frame)
        self.marca_entry.grid(row=1, column=1, sticky="EW", padx=(10, 0), pady=(10, 0))

        ttk.Label(form_frame, text="Cor", style="Info.TLabel").grid(row=2, column=0, sticky="W", pady=(10, 0))
        self.cor_entry = ttk.Entry(form_frame)
        self.cor_entry.grid(row=2, column=1, sticky="EW", padx=(10, 0), pady=(10, 0))

        ttk.Label(form_frame, text="Andar", style="Info.TLabel").grid(row=3, column=0, sticky="W", pady=(10, 0))
        self.andar_combo = ttk.Combobox(form_frame, values=["Andar 1", "Andar 2", "Andar 3"], state="readonly")
        self.andar_combo.current(0)
        self.andar_combo.grid(row=3, column=1, sticky="EW", padx=(10, 0), pady=(10, 0))

        adicionar_button = ttk.Button(form_frame, text="Adicionar carro", command=self.adicionar_carro, style="Accent.TButton")
        adicionar_button.grid(row=4, column=0, columnspan=2, pady=(18, 0), sticky="EW")

        limpar_button = ttk.Button(form_frame, text="Limpar campos", command=self.limpar_campos, style="Secondary.TButton")
        limpar_button.grid(row=5, column=0, columnspan=2, pady=(10, 0), sticky="EW")

        self.status_label = ttk.Label(form_frame, text="Campos obrigatórios: placa, marca, cor, andar.", style="Hint.TLabel")
        self.status_label.grid(row=6, column=0, columnspan=2, pady=(12, 0), sticky="W")

        info_frame = ttk.Frame(form_frame)
        info_frame.grid(row=7, column=0, columnspan=2, sticky="EW", pady=(12, 0))
        info_frame.columnconfigure(0, weight=1)
        self.total_label = ttk.Label(info_frame, text="Total de carros: 0", style="Info.TLabel")
        self.total_label.grid(row=0, column=0, sticky="W")

        self.floor_counts = {}
        for index, andar in enumerate(["Andar 1", "Andar 2", "Andar 3"], start=1):
            label = ttk.Label(info_frame, text=f"{andar}: 0", style="Hint.TLabel")
            label.grid(row=index, column=0, sticky="W", pady=(2, 0))
            self.floor_counts[andar] = label

        list_frame = ttk.Labelframe(main_frame, text="Carros estacionados", style="Section.TLabelframe")
        list_frame.grid(row=1, column=1, sticky="NSEW", pady=(12, 0))
        list_frame.columnconfigure(0, weight=1)
        list_frame.rowconfigure(0, weight=1)

        columns = ("numero", "placa", "marca", "cor", "andar")
        self.carros_tree = ttk.Treeview(list_frame, columns=columns, show="headings", selectmode="browse")
        self.carros_tree.heading("numero", text="Nº")
        self.carros_tree.heading("placa", text="Placa")
        self.carros_tree.heading("marca", text="Marca")
        self.carros_tree.heading("cor", text="Cor")
        self.carros_tree.heading("andar", text="Andar")
        self.carros_tree.column("numero", width=40, anchor="center")
        self.carros_tree.column("placa", width=100, anchor="center")
        self.carros_tree.column("marca", width=120, anchor="center")
        self.carros_tree.column("cor", width=100, anchor="center")
        self.carros_tree.column("andar", width=90, anchor="center")
        self.carros_tree.grid(row=0, column=0, sticky="NSEW")

        scrollbar_y = ttk.Scrollbar(list_frame, orient="vertical", command=self.carros_tree.yview)
        scrollbar_y.grid(row=0, column=1, sticky="NS")
        scrollbar_x = ttk.Scrollbar(list_frame, orient="horizontal", command=self.carros_tree.xview)
        scrollbar_x.grid(row=1, column=0, sticky="EW")
        self.carros_tree.configure(yscroll=scrollbar_y.set, xscroll=scrollbar_x.set)

        self.atualizar_lista()

    def adicionar_carro(self):
        placa = self.placa_entry.get().strip().upper()
        marca = self.marca_entry.get().strip().title()
        cor = self.cor_entry.get().strip().title()
        andar = self.andar_combo.get()

        if not placa or not marca or not cor:
            messagebox.showwarning("Aviso", "Preencha placa, marca e cor antes de adicionar.")
            return

        self.estacionamento.adicionar_carro(placa, marca, cor, andar)
        self.limpar_campos()
        self.atualizar_lista()
        messagebox.showinfo("Sucesso", f"Carro {placa} ({marca}, {cor}) adicionado em {andar}.")

    def limpar_campos(self):
        self.placa_entry.delete(0, tk.END)
        self.marca_entry.delete(0, tk.END)
        self.cor_entry.delete(0, tk.END)
        self.andar_combo.current(0)

    def atualizar_lista(self):
        carros = self.estacionamento.listar_carros()
        self.carros_tree.delete(*self.carros_tree.get_children())

        contador = 1
        for andar, placa_list in carros.items():
            for carro in placa_list:
                self.carros_tree.insert(
                    "",
                    tk.END,
                    values=(contador, carro["placa"], carro["marca"], carro["cor"], andar),
                )
                contador += 1

        self.total_label.config(text=f"Total de carros: {self.estacionamento.total_carros()}")
        for andar, label in self.floor_counts.items():
            label.config(text=f"{andar}: {len(carros[andar])}")

if __name__ == "__main__":
    root = tk.Tk()
    app = EstacionamentoApp(root)
    root.mainloop()
