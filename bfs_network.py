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
from collections import deque
import sys

# Friend network
friends = {
    "Vlanda": ["Vlanda", "Truly", "Kim"],
    "Kim": ["Truc", "Han"],
    "Truly": ["Kim", "Truc"],
    "Annie": ["Kim", "Quy"],
    "Quy": ["Annie", "Kim"],
    "lam": ["Vlanda"]
}

def find():
    name = input("Enter friend name: ")
    if name in friends:
        # BFS to find all friends
        visited = set()
        q = deque([name])
        result = []
        while q:
            node = q.popleft()
            if node not in visited:
                visited.add(node)
                if node != name:
                    result.append(node)
                for f in friends.get(node, []):
                    if f not in visited:
                        q.append(f)
        print(f"\nFriends of {name}: {', '.join(friends[name])}")
        print(f"All network connections: {', '.join(result)}")
    else:
        print(f"\n{name} not found!")
        print(f"Available names: {', '.join(friends.keys())}")

# Run in terminal
print("=== FRIEND NETWORK FINDER ===\n")
while True:
    find()
    print("\n" + "-"*30)
    again = input("Search again? (y/n): ").lower()
    if again != 'y':
        print("Goodbye!")
        break 
