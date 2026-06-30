from rdflib import Graph

g = Graph()

g.parse("https://www.w3.org/People/Berners-Lee/card")

for subj,pred,obj in g:
    if (subj,pred,obj) not in g:
        raise Exception("Il n'y a pas de déclarations dans le graphe !")

print(f'Le graphe à {len(g)} déclarations.')

# Print le graphe en format "turtle"
print(g.serialize(format="turtle"))