import networkx as nx
from database.dao import DAO


class Model:
    def __init__(self):
        self._nodes=[]
        self._edges=None
        self.G = nx.Graph()

    def build_graph(self, year: int):
        """
        Costruisce il grafo (self.G) delle stazioni considerando solo le tratte
        con campo `anno` <= year passato come argomento.
        Quindi il grafo avrà solo i nodi che appartengono almeno ad una tratta, non tutti quelli disponibili.
        :param year: anno limite fino al quale selezionare le tratte da includere.
        """
        # TODO
        self.G.clear()
        diz_stazioni={}
        self._nodes=DAO.get_stazione()
        for s in self._nodes:
            diz_stazioni[s.id]=s

        tratta=DAO.get_tratta()
        for t in tratta:
            if t.anno<=year:
                s1=t.id_stazione1
                s2=t.id_stazione2
                stazione1=diz_stazioni[s1]
                stazione2=diz_stazioni[s2]

                self.G.add_edge(stazione1,stazione2)






    def get_nodes(self):
        """
        Restituisce la lista delle stazioni presenti nel grafo.
        :return: lista delle stazioni presenti nel grafo.
        """
        # TODO
        stazioni = []
        for nodo in self.G.nodes():
            stazioni.append(nodo)
        return sorted(stazioni)
    #le ordina in ordine crescente di id in base alla def lt implementata eìnel stazione.py



    def get_num_neighbors(self, node):
        """
        Restituisce il grado (numero di vicini diretti) del nodo stazione.
        :param node: una stazione (cioè un nodo del grafo)
        :return: numero di vicini diretti del nodo indicato
        """
        # TODO
        return len(list(self.G.neighbors(node)))
    #trovo tutti i vicini diretti senza cambi a quella stazione con .neighbors,
    # li metto in una lista e trovo la sua lunghezza, uso come parametro la stazione
    #di cui voglio trovare i vicini

    def get_num_connected_components(self):
        """
        Restituisce il numero di componenti connesse del grafo.
        :return: numero di componenti connesse
        """
        # TODO
        return  nx.number_connected_components(self.G)
    #ricerca le singolo componenti, che per fare un paragone sono come le parti in italia
    #quali la penisola , la sicilia e la sarsegna, sono blocchi non collegati tra di loro in
    #un unico grafo ma hanno dei propri collegamenti in cui una stazione puo raggiungere
    #tutte le altre , se non senza cambi anche con 1,2 ,3 ecc... cambi





    #funzioni già fornite per questo da nx
    def get_reachable_bfs(self, start):
        # Crea l'albero della visita in ampiezza partendo da start
        tree = nx.bfs_tree(self.G, start)
        nodi = list(tree.nodes())
        nodi.remove(start)  # La docstring chiede di escludere il nodo di partenza
        return nodi
    #con cerchi concentrici con origine in start incontro tutte le stazioni raggiungibili da start
    #sia che la tratta abbia 0 cambi che 1,2,3 ecc.. incotro tutte le fermate della componente

    def get_reachable_dfs(self, start):
        # Crea l'albero della visita in profondità partendo da start
        tree = nx.dfs_tree(self.G, start)
        nodi = list(tree.nodes())
        nodi.remove(start)
        return nodi

    def get_reachable(self, start):
        """
        Deve eseguire almeno 2 delle 3 tecniche indicate nella traccia:
        * Metodi NetworkX: `dfs_tree()`, `bfs_tree()`
        * Algoritmo ricorsivo DFS
        * Algoritmo iterativo
        per ottenere l'elenco di stazioni raggiungibili da `start` e deve restituire uno degli elenchi calcolati.
        :param start: nodo di partenza, da non considerare nell'elenco da restituire.

        ESEMPIO
        a = self.get_reachable_bfs_tree(start)
        b = self.get_reachable_iterative(start)
        b = self.get_reachable_recursive(start)

        return a
        """
        # TODO
        a = self.get_reachable_bfs(start)
        b = self.get_reachable_dfs(start)
        print(f"BFS: {len(a)} stazioni | DFS: {len(b)} stazioni")
        return a

    def get_reachable_iterative(self, start):
        visitati = [] #ci aggiungo le stazioni trovate senza duplicati
        da_visitare = [start]  #lista con già dentro start poi da togliere, qua si mettono tutte le stazioni visitate
        # che però devo visitare bene a loro volta come ho fatto all'inizio con start per trovare i loro di vicini
        while da_visitare:
            nodo_corrente = da_visitare.pop(0)  # Estrae il primo elemento della lista (indice 0)
            for vicino in self.G.neighbors(nodo_corrente):
                if vicino not in visitati and vicino != start:
                    visitati.append(vicino)
                    da_visitare.append(vicino)
        return visitati


    def get_reachable_recursive(self, start):
        visitati = []
        self._ricorsione(start, visitati)
        visitati.remove(start)  # Rimuove il nodo di partenza come richiesto
        return visitati
    def _ricorsione(self, nodo, visitati):
        visitati.append(nodo)
        for vicino in self.G.neighbors(nodo):
            if vicino not in visitati:
                self._ricorsione(vicino, visitati)

