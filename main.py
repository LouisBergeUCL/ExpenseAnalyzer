data = {
    "Alimentation" : {
        "Courses Lidl" : 45,
        "Restaurant" : 28,
        "Courses Carrefour" : 32
    },
    "Loisirs" : {
        "Cinéma" : 14,
        "Jeu vidéo" : 49
    },
    "Technologie" : {
        "Abonnement Spotify" : 12,
        "Souris gaming" : 65
    },
    "Transport" : {
        "Bus" : 20
    }
}

def calculate_total(data):
    total = 0
    for category in data.keys():
        for expense in data[category].keys():
            total += data[category][expense]
    return total

def calculate_by_category(data):
    category_totals = {}
    for category in data.keys():
        total = 0
        for expense in data[category].keys():
            total += data[category][expense]
        category_totals[category] = total
    return category_totals

print(calculate_by_category(data))