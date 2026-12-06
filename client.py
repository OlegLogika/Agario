from socket import socket, AF_INET, SOCK_STREAM
from threading import Thread
from customtkinter import*

class ConnectWindow(CTk):
    def __init__(self):
        super().__init__()
        self.name, self.host, self.port, self.ok = "Player", "localhost", 8080, False
        self.title("Agario"); self.geometry("250x230")
        self.n = CTkEntry(self, placeholder_text="Ім'я гравця")
        self.n.pack(pady=6, padx=15, fill="x")
        self.n = CTkEntry(self, placeholder_text="Хост(localhost)")
        self.n.pack(pady=6, padx=15, fill="x")
        self.n = CTkEntry(self, placeholder_text="Порт(8080)")
        self.n.pack(pady=6, padx=15, fill="x")
        CTkButton(self, text="Грати", command=self.go).pack(pady=12, padx=10, fill="x")

def go(self):
    self.name = (self.n.get().strip() or "Player").replace(",", "_").replace("|","")
    self.host = (self.n.get().strip() or "localhost")
    try: 
        self.port = int(self.p.get().strip() or 8080)
    except ValueError:
        return
    self.ok = True
    self.destroy()

win = ConnectWindow();
win.mainloop()
if not win.ok: exit()
sock = socket(AF_INET, SOCK_STREAM)
sock.connect((win.host, win.port))
my_id = int(sock.recv(128).decode().split('\n')[0].split(',')[0])
sock.settimeout(0.5)

from agario import*

player = Player()
foods = [Ball_enemy() for _ in range(20)]
font = pg.font.Font(None, 24)
other, running, lose = [], True, False
