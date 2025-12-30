import marimo

__generated_with = "0.18.4"
app = marimo.App()


@app.cell
def _():
    from anytree import Node, RenderTree
    import sqlite3
    import anytree

    # Verbindung zur DB herstellen
    conn = sqlite3.connect("ki_modelle.db")
    cursor = conn.cursor()

    cursor.execute("SELECT modell,typ,lizenz FROM modelle")
    rows = cursor.fetchall()

    # Knoten anlegen
    nodes = {}
    for id, name, parent_id in rows:
        nodes[id] = Node(name, parent=nodes.get(parent_id))

    # Wurzel finden (ohne Parent)
    root = [n for n in nodes.values() if n.is_root][0]

    # Baum ausgeben
    for pre, fill, node in RenderTree(root):
        print(f"{pre}{node.name}")
    return


if __name__ == "__main__":
    app.run()
