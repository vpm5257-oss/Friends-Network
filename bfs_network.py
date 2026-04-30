from collections import deque
import tkinter as tk
from tkinter import PhotoImage, ttk
import networkx as nx
import matplotlib.pyplot as plt

class User:
    def __init__(self, name, username, friends=None):
        self.name = name
        self.username = username
        self.friends = friends if friends else []

    def __str__(self):
        return f"{self.name}, {self.username}, Friends: {self.friends}"

# Example database
database = [
    User("Vlada", "vlada01", ["Kim01","maria22", "johnny_k"]),
    User("Kim", "Kim01", ["vlada01","Truc02"]),
    User("Truc", "Truc02", ["Kim01"]),
    User("Han ","Han03", ["Truc02"]),
    User("Annie", "Annie04", ["Han03"]),
    User("Quy", "Quy05", ["Annie04"]),
    User("Lam", "Lam06", ["Quy05"]),
    User("Maria", "maria22", ["vlada01"]),
    User("Johnny", "johnny_k", [])
]

#Converts database into a dictionary for fast lookup
user_map = {u.username: u for u in database}


def mutual_friends(userA, userB):
#Returns number of mutual friends between two users
    setA = set(user_map[userA].friends)
    setB = set(user_map[userB].friends)
    return len(setA & setB)


def closeness_weight(userA, userB):
#Computes weight based on mutual friends 
    m = mutual_friends(userA, userB)
    return 1 / (1 + m)


def build_weighted_graph(database):
    graph = {}

    for user in database:
        graph[user.username] = {}
        for friend in user.friends:
            if friend in user_map:  # ensures the friend exists
                weight = closeness_weight(user.username, friend)
                graph[user.username][friend] = weight

    return graph

def build_bfs_graph(database):
    graph = {}

    for user in database:
        graph[user.username] = []
        for friend in user.friends:
            if friend in user_map:
                graph[user.username].append(friend)

    return graph

weighted_graph = build_weighted_graph(database)
bfs_graph = build_bfs_graph(database)

def bfs(start, target, graph):
    visited = set()
    queue = deque([[start]])

    while queue:
        path = queue.popleft()
        node = path[-1]

        if node == target:
            return path

        if node not in visited:
            visited.add(node)

            for neighbor in graph[node]:
                new_path = list(path)
                new_path.append(neighbor)
                queue.append(new_path)

    return None

#---Adds a new user to the database and updates the user map----
def add_user(name, username):
    if username in user_map:
        return False  # user already exists

    new_user = User(name, username, [])
    database.append(new_user)
    user_map[username] = new_user
    return True

#---removes a user from the database and updates--
def remove_user(username):
    if username not in user_map:
        return False

    # Remove from database list
    global database
    database = [u for u in database if u.username != username]

    # Remove from user_map
    del user_map[username]

    # Remove from all friends lists
    for u in database:
        if username in u.friends:
            u.friends.remove(username)

    return True

#---Adds a friend relationship between two users---
def add_friend(userA, userB):
    if userA not in user_map or userB not in user_map:
        return False, "One or both users do not exist."

    if userB in user_map[userA].friends:
        return False, "They are already friends."

    user_map[userA].friends.append(userB)

    # If mutual friendships:
    user_map[userB].friends.append(userA)

    return True, "Friend added successfully."

#----Removes a friend relationship between two users-------

def remove_friend(userA, userB):
    if userA not in user_map or userB not in user_map:
        return False, "One or both users do not exist."

    if userB not in user_map[userA].friends:
        return False, "They are not friends."

    user_map[userA].friends.remove(userB)

    if userA in user_map[userB].friends:
        user_map[userB].friends.remove(userA)

    return True, "Friend removed successfully."

def refresh_graph():
    global weighted_graph
    weighted_graph = build_weighted_graph(database)


#---------------Builds the weighted graph-----------------
weighted_graph = build_weighted_graph(database)

def show_graph(weighted_graph):
    G = nx.DiGraph()  # directed graph (friendships are directional)

    # Add edges with weights
    for user, edges in weighted_graph.items():
        for friend, weight in edges.items():
            G.add_edge(user, friend, weight=weight)

    # Layout for nice spacing
    pos = nx.spring_layout(G, seed=50)

    # Draw nodes
    nx.draw_networkx_nodes(G, pos, node_size=1500, node_color="#87CEFA")

    # Draw labels
    nx.draw_networkx_labels(G, pos, font_size=10, font_weight="bold")

    # Draw edges
    nx.draw_networkx_edges(G, pos, arrowstyle="->", arrowsize=20)

    # Draw edge weights
    edge_labels = nx.get_edge_attributes(G, "weight")
    edge_labels = {k: f"{v:.2f}" for k, v in edge_labels.items()}
    nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels)

    plt.title("Friendship Network (Weighted Graph)")
    plt.axis("off")
    plt.show()


#------Setting up the GUI---------

def show_user_info(event=None):
    username = user_select.get()
    user = user_map[username]

    # Clear previous text
    info_box.delete("1.0", tk.END)

    # Display user info
    info_box.insert(tk.END, f"Name: {user.name}\n")
    info_box.insert(tk.END, f"Username: {user.username}\n\n")

    info_box.insert(tk.END, "Friends:\n")
    for f in user.friends:
        info_box.insert(tk.END, f"  - {f}\n")

    info_box.insert(tk.END, "\nWeighted Edges:\n")
    for friend, weight in weighted_graph[username].items():
        info_box.insert(tk.END, f"  {username} → {friend} : weight = {weight:.2f}\n")

def open_add_user_window():
    win = tk.Toplevel(root)
    win.title("Add User")

    tk.Label(win, text="Name:").pack()
    name_entry = tk.Entry(win)
    name_entry.pack()

    tk.Label(win, text="Username:").pack()
    username_entry = tk.Entry(win)
    username_entry.pack()

    def submit():
        name = name_entry.get()
        username = username_entry.get()

        if add_user(name, username):
            refresh_graph()
            user_select['values'] = list(user_map.keys())
            win.destroy()
        else:
            tk.Label(win, text="Username already exists!", fg="red").pack()

    tk.Button(win, text="Add User", command=submit).pack(pady=5)

def open_remove_user_window():
    win = tk.Toplevel(root)
    win.title("Remove User")

    tk.Label(win, text="Username to remove:").pack()
    username_entry = tk.Entry(win)
    username_entry.pack()

    def submit():
        username = username_entry.get()

        if remove_user(username):
            refresh_graph()
            user_select['values'] = list(user_map.keys())
            win.destroy()
        else:
            tk.Label(win, text="User not found!", fg="red").pack()

    tk.Button(win, text="Remove User", command=submit).pack(pady=5)


# Main window
root = tk.Tk()
root.title("Friendship Network Viewer")
root.geometry("500x400")
root.config(background="#b283ba")
root.resizable(False, False)

icon = PhotoImage(file='network_icon.png')
root.iconphoto(False, icon)

notebook = ttk.Notebook(root)
notebook.pack(expand=True, fill="both", pady=10)


#======User Info Tab========
User_Info_tab = ttk.Frame(notebook)
notebook.add(User_Info_tab, text="Lookup User info")

# Dropdown label--------------
label = tk.Label(User_Info_tab, text="Select a user:")
label.pack(pady=5)

# Dropdown menu
user_select = ttk.Combobox(User_Info_tab, values=list(user_map.keys()), state="readonly")
user_select.pack(pady=5)
user_select.bind("<<ComboboxSelected>>", show_user_info)

# Text box to display info
info_box = tk.Text(User_Info_tab, height=20, width=60)
info_box.pack(pady=10)

#======Add/Remove User Tab========
user_tab = ttk.Frame(notebook)
notebook.add(user_tab, text="Manage Users")

# Add/Remove User buttons

add_frame = ttk.LabelFrame(user_tab, text="Add User")
add_frame.pack(fill="x", padx=10, pady=10)

tk.Button(user_tab, text="Add User", command=open_add_user_window).pack(pady=10)
tk.Button(user_tab, text="Remove User", command=open_remove_user_window).pack(pady=10)

#======Add/Remove Friend Tab========

friend_tab = ttk.Frame(notebook)
notebook.add(friend_tab, text="Manage Friends")

# --- Add Friend Section ---
add_frame = ttk.LabelFrame(friend_tab, text="Add Friend")
add_frame.pack(fill="x", padx=10, pady=10)

tk.Label(add_frame, text="User:").pack()
add_user_entry = tk.Entry(add_frame)
add_user_entry.pack()

tk.Label(add_frame, text="Friend to Add:").pack()
add_friend_entry = tk.Entry(add_frame)
add_friend_entry.pack()

add_friend_msg = tk.Label(add_frame, text="", fg="red")
add_friend_msg.pack()

def add_friend_submit():
    userA = add_user_entry.get()
    userB = add_friend_entry.get()

    success, msg = add_friend(userA, userB)
    add_friend_msg.config(text=msg)

    if success:
        refresh_graph()
        show_user_info()

tk.Button(add_frame, text="Add Friend", command=add_friend_submit).pack(pady=5)

# --- Remove Friend Section ---
remove_frame = ttk.LabelFrame(friend_tab, text="Remove Friend")
remove_frame.pack(fill="x", padx=10, pady=10)

tk.Label(remove_frame, text="User:").pack()
remove_user_entry = tk.Entry(remove_frame)
remove_user_entry.pack()

tk.Label(remove_frame, text="Friend to Remove:").pack()
remove_friend_entry = tk.Entry(remove_frame)
remove_friend_entry.pack()

remove_friend_msg = tk.Label(remove_frame, text="", fg="red")
remove_friend_msg.pack()

def remove_friend_submit():
    userA = remove_user_entry.get()
    userB = remove_friend_entry.get()

    success, msg = remove_friend(userA, userB)
    remove_friend_msg.config(text=msg)

    if success:
        refresh_graph()
        show_user_info()

tk.Button(remove_frame, text="Remove Friend", command=remove_friend_submit).pack(pady=5)


#------------Show Graph button---------------
graph_button = tk.Button(root, text="Show Friendship Graph", command=lambda: show_graph(weighted_graph),
                          bg="#87CEFA", fg="black", font=("Arial", 10, "bold"))
graph_button.pack(pady=10)
graph_button.place(x=320, y=350)


root.mainloop()
