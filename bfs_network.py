from collections import deque
from tkinter import *

#------Setting up the GUI---------
window = Tk()
window.geometry("620x620")
window.title("Friends Network")
icon = PhotoImage(file='network_icon.png')
window.iconphoto(True, icon)
window.config(background="white")

#___________Widgets______________
photo = PhotoImage(file="")
label = Label(window,text="Aloha, this is a GUI for friendship networks!",
              font=('Comic Sans MS',15),
              fg="#3f18a0",
              bg="#777cc2",
              relief=GROOVE,
              bd=10,
              padx=10,
              pady=10)
label.place(x=5,y=10)

window.mainloop() #note: make sure this comes last after adding the elements.



#------BFS Algorithm--------------
def bfs(graph, start):
    visited = set()
    queue = deque([start])
    visited.add(start)

    while queue:
        node = queue.popleft()
        print(node)

        for neighbor in graph[node]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)

#-----Add/Remove Connections-------

#-----Update Graph-----------------
