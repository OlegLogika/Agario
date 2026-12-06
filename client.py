from socket import socket, AF_INET, SOCK_STREAM
from threading import Thread
from customtkinter import *

class ConnectWindow(CTk):
    def __init__(self):
        super().__init__()
        self.name, self.host, self.port, self.ok ="Player", "localhost", 8080, False
        self.title("Agario"); self.geometry("250x230")
        self.n =CTkEntry(self, placeholder_text="Ім'я гравця");
        self.n.pack(pady=6, padx=15, fill="x")
        self.n =CTkEntry(self, placeholder_text="Хост(localhost)");
        self.n.pack(pady=6, padx=15, fill="x")
        self.n =CTkEntry(self, placeholder_text="Порт(8080)");
        self.n.pack(pady=6, padx=15, fill="x")
        CTkButton(self, text="Грати", command = self.go).pack(pady=12, padx=10, fill="x")

    def go(self):
        self.name = (self.n.get().strip() or "Player").replace(",", "").replace("|", "")
        self.host = (self.n.get().strip() or "localhost")
        try:
            self.port = int(self.n.get().strip() or 8080)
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

from agario import *
player = Player()
food = [Ball_enemy() for _ in range(20)]
font = pg.font.Font(None, 24)
other, running, lose = [], True, False

def recv_loop():
    global other, lose
    buf =""
    while running:
        try:
            chunk = sock.recv(4096).decode()
            if not chunk: break
            buf += chunk
            while '\n' in buf:
                line, buf = buf.split('\n', 1)
                if line == "LOSE":
                    lose = TRUE
                elif line.startswith("GROW:"):
                    player.size += int(line[5:])
                elif line:
                    other = [list(map(int, p.split(',')[:4]))+[p.split(',')[4]]
                             for p in line.split('|') if len(p.split(','))==5]
        except: pass

Thread(target=recv_loop, daemon=True).start()
while running:
    for e in pg.event.get():
        if e.type == pg.QUIT:
            running = False
        window.fill('red')
        for pid, px, py, pr, pname, in other:
            if pid != my_id:
                pg.draw.circle(window, (0,120,255),
                                (px, py), pr)
                window.blit(font.render(pname, 1, 
                                        (255, 255, 255)), (px - 20, py - pr-20))
                if not lose:
                    player.draw()
                    for f in foods: f.draw()
                    player.eat(foods)
                player.update(pg.key.get_pressed())
                try: sock.send(f"{my_id},{player.x},{player.y},{player.size},{win.name}\n".encode())
                except: pass
                else:
                    window.blit(pg.font.Font(None, 50).render("U lose!", 1,(255, 255, 255)),(140, 180))
                    pg.display.flip()
                    clock.tick(60)
                    sock.close(); 
                    pg.quit()