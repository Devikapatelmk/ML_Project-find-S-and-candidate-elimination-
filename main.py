import csv

# Load data
with open('data.csv') as f:
    data = list(csv.reader(f))

# Split data
concepts = [row[:-1] for row in data[1:]]
target = [row[-1] for row in data[1:]]

# -------- FIND-S --------
def find_s(concepts, target):
    specific_h = concepts[0].copy()

    for i, h in enumerate(concepts):
        if target[i] == "Yes":
            for x in range(len(specific_h)):
                if h[x] != specific_h[x]:
                    specific_h[x] = '?'
    return specific_h

# -------- CANDIDATE ELIMINATION --------
def candidate_elimination(concepts, target):
    n = len(concepts[0])
    S = ['0'] * n
    G = [['?'] * n]

    for i, instance in enumerate(concepts):
        if target[i] == "Yes":
            for j in range(n):
                if S[j] == '0':
                    S[j] = instance[j]
                elif S[j] != instance[j]:
                    S[j] = '?'

            G = [g for g in G if all(g[k] == '?' or g[k] == S[k] for k in range(n))]

        else:
            new_G = []
            for g in G:
                for j in range(n):
                    if g[j] == '?':
                        new_h = g.copy()
                        new_h[j] = S[j]
                        new_G.append(new_h)
            G = new_G

    return S, G

# -------- OUTPUT --------
print("=== FIND-S RESULT ===")
print(find_s(concepts, target))

print("\n=== CANDIDATE ELIMINATION RESULT ===")
S, G = candidate_elimination(concepts, target)
print("S:", S)
print("G:", G)