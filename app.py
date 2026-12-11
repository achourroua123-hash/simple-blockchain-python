# Importation des bibliothèques
import hashlib  # Importe la bibliothèque hashlib pour le hachage cryptographique
import time     # Importe la bibliothèque time pour la gestion des horodatages


class Block:
    def __init__(self, index, previous_hash, data, timestamp=None):
        self.index = index                        # L'index du bloc
        self.previous_hash = previous_hash        # Le hash du bloc précédent
        self.data = data                          # Les transactions dans le bloc
        self.timestamp = timestamp or time.time() # Horodatage du bloc
        self.hash = self.calculate_hash()         # Le hash du bloc actuel

    def calculate_hash(self):
        # Combiner les données du bloc pour créer un hash
        block_string = f"{self.index}{self.previous_hash}{self.data}{self.timestamp}"
        return hashlib.sha256(block_string.encode()).hexdigest()  # Hash du bloc


class Blockchain:
    def __init__(self):
        self.chain = []
        self.create_genesis_block()

    def create_genesis_block(self):
        # Créer le premier bloc de la blockchain
        genesis_block = Block(index=0, previous_hash="0", data=[])
        self.chain.append(genesis_block)

    def add_block(self, data):
        # Ajouter un nouveau bloc à la blockchain
        previous_block = self.chain[-1]
        new_block = Block(
            index=len(self.chain),
            previous_hash=previous_block.hash,
            data=data,
        )
        self.chain.append(new_block)

    def is_chain_valid(self):
        # Vérifier l'intégrité de la blockchain en comparant les hash
        for i in range(1, len(self.chain)):
            current_block = self.chain[i]
            previous_block = self.chain[i - 1]

            # Vérifier le hash du bloc actuel
            if current_block.hash != current_block.calculate_hash():
                print(f"Le bloc {i} a été compromis.")
                return False

            # Vérifier que le hash du bloc précédent correspond
            if current_block.previous_hash != previous_block.hash:
                print(f"Le bloc {i-1} a été compromis.")
                return False

        return True


if __name__ == "__main__":
    # Exemple d'utilisation :
    blockchain = Blockchain()

    # Ajouter des blocs avec des transactions
    blockchain.add_block("Alice envoie 10 TND à Bob")
    blockchain.add_block("Bob envoie 5 TND à Charlie")
    blockchain.add_block("Charlie envoie 2 TND à Dina")
    blockchain.add_block("Dina envoie 1 TND à Alice")

    # Afficher les blocs
    for block in blockchain.chain:
        print(f"  Index du Bloc {block.index}:")
        print(f"  Donnée: {block.data}")
        print(f"  Hash: {block.hash}")
        print(f"  Previous Hash: {block.previous_hash}")
        print()

    # Vérifier l'intégrité de la blockchain
    if blockchain.is_chain_valid():
        print("La blockchain est valide.")
    else:
        print("La blockchain n'est pas valide..")

    # Simulation d'attaque : modifier une transaction dans un bloc existant
    blockchain.chain[1].data = "MODIFICATION DE CONTENU "  # Modification malveillante

    # Vérifier à nouveau l'intégrité
    if blockchain.is_chain_valid():
        print("La blockchain est valide.")
    else:
        print("La blockchain n'est pas valide.")
