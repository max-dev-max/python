# script notes - NE PAS TOUCHER CA MARCHE
# modifie par JP puis par Sam puis par moi
import sys
d = []
e = []
t = 0
x1 = {}
x2 = {}
x3 = {}
f = "notes.csv"
if len(sys.argv) > 1:
    f = sys.argv[1]
fi = open(f, encoding="utf-8")
l = fi.readlines()
fi.close()
n = 0
for a in l:
    n = n + 1
    if n == 1:
        continue
    a = a.strip()
    if a == "":
        continue
    p = a.split(",")
    if len(p) != 4:
        e.append("ligne " + str(n) + " : mauvais format")
        continue
    if p[0] == "":
        e.append("ligne " + str(n) + " : nom manquant")
        continue
    try:
        q = float(p[2])
    except:
        e.append("ligne " + str(n) + " : note invalide (" + p[2] + ")")
        continue
    if q < 0 or q > 20:
        e.append("ligne " + str(n) + " : note hors bareme (" + p[2] + ")")
        continue
    try:
        c = int(p[3])
    except:
        e.append("ligne " + str(n) + " : coefficient invalide")
        continue
    d.append([p[0], p[1], q, c])
    t = t + 1

# calcul par etudiant
for r in d:
    if r[0] in x1:
        x1[r[0]] = x1[r[0]] + r[2] * r[3]
        x2[r[0]] = x2[r[0]] + r[3]
    else:
        x1[r[0]] = r[2] * r[3]
        x2[r[0]] = r[3]

# moyenne
for k in x1:
    x3[k] = x1[k] / x2[k]

print("=" * 40)
print("RAPPORT DE NOTES")
print("=" * 40)
print("Lignes valides : " + str(t))
print("Lignes rejetees : " + str(len(e)))
for z in e:
    print("  - " + z)
print("")
print("MOYENNES PAR ETUDIANT")
print("-" * 40)
# tri (a la main)
o = []
for k in x3:
    o.append(k)
i = 0
while i < len(o):
    j = i + 1
    while j < len(o):
        if x3[o[j]] > x3[o[i]]:
            tmp = o[i]
            o[i] = o[j]
            o[j] = tmp
        elif x3[o[j]] == x3[o[i]]:
            if o[j] < o[i]:
                tmp = o[i]
                o[i] = o[j]
                o[j] = tmp
        j = j + 1
    i = i + 1
for k in o:
    m = x3[k]
    if m >= 16:
        s = "Tres bien"
    elif m >= 14:
        s = "Bien"
    elif m >= 12:
        s = "Assez bien"
    elif m >= 10:
        s = "Passable"
    else:
        s = "Ajourne"
    print(k + " : " + str(round(m, 2)) + " (" + s + ")")
print("")

# stats par matiere
print("STATISTIQUES PAR MATIERE")
print("-" * 40)
ma = []
for r in d:
    if r[1] not in ma:
        ma.append(r[1])
ma.sort()
for w in ma:
    s1 = 0
    c1 = 0
    mx = -1
    mn = 21
    bb = ""
    for r in d:
        if r[1] == w:
            s1 = s1 + r[2]
            c1 = c1 + 1
            if r[2] > mx:
                mx = r[2]
                bb = r[0]
            if r[2] < mn:
                mn = r[2]
    print(w + " : moyenne " + str(round(s1 / c1, 2)) + ", min " + str(mn) + ", max " + str(mx) + " (" + bb + ")")
print("")

# repartition des mentions
print("REPARTITION DES MENTIONS")
print("-" * 40)
tb = 0
bi = 0
ab = 0
pa = 0
aj = 0
for k in x3:
    m = x3[k]
    if m >= 16:
        tb = tb + 1
    elif m >= 14:
        bi = bi + 1
    elif m >= 12:
        ab = ab + 1
    elif m >= 10:
        pa = pa + 1
    else:
        aj = aj + 1
print("Tres bien : " + str(tb))
print("Bien : " + str(bi))
print("Assez bien : " + str(ab))
print("Passable : " + str(pa))
print("Ajourne : " + str(aj))
print("")

# admis / ajournes
print("DECISION DU JURY")
print("-" * 40)
ad = []
aj2 = []
for k in o:
    if x3[k] >= 10:
        ad.append(k)
    else:
        aj2.append(k)
print("Admis (" + str(len(ad)) + ") : " + ", ".join(ad))
print("Ajournes (" + str(len(aj2)) + ") : " + ", ".join(aj2))
if len(x3) > 0:
    v = 0
    for k in x3:
        v = v + x3[k]
    print("Moyenne de la classe : " + str(round(v / len(x3), 2)))
    print("Taux de reussite : " + str(round(len(ad) * 100 / len(x3), 1)) + " %")
print("")

# le meilleur
print("MAJOR DE PROMOTION")
print("-" * 40)
if len(o) > 0:
    k = o[0]
    m = x3[k]
    if m >= 16:
        s = "Tres bien"
    elif m >= 14:
        s = "Bien"
    elif m >= 12:
        s = "Assez bien"
    elif m >= 10:
        s = "Passable"
    else:
        s = "Ajourne"
    print(k + " avec " + str(round(m, 2)) + " (" + s + ")")
    for r in d:
        if r[0] == k:
            print("  " + r[1] + " : " + str(r[2]) + " (coef " + str(r[3]) + ")")
print("=" * 40)
