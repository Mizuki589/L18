import pyxel 
pyxel.init(60,40)

player={
    "x":10,"y":10,"w":5,"h":5,"color":0
}

def uppdate():
    if pyxel.btn(pyxel.KEY_RIGHT):
        player["x"]+=1
    if pyxel.btn(pyxel.KEY_LEFT):
        player["x"]-=1
    if pyxel.btn(pyxel.KEY_UP):
        player["y"]-=1
    if pyxel.btn(pyxel.KEY_DOWN):
        player["y"]+=1
    
def draw():
    pyxel.cls(7)
    pyxel.rect(player["x"],player["y"],player["w"],player["h"],player["color"])
pyxel.run(uppdate,draw)
    
