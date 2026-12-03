from main import calculate_total, calculate_by_category, get_most_expensive_category, calculate_average_expense, rank_expenses, get_extreme_expenses

test_data = {
    "Alimentation": {
        "Courses Delhaize": 58,
        "Boulangerie": 12,
        "Fast-food": 19
    },
    "Loisirs": {
        "Bowling": 25,
        "Concert": 75
    },
    "Transport": {
        "Train": 35,
        "Parking": 8
    },
    "Technologie": {
        "Clavier": 89,
        "Abonnement logiciel": 15
    }
}

assert calculate_total(test_data) == 336
assert calculate_by_category(test_data) == {'Alimentation': 89, 'Loisirs': 100, 'Transport': 43, 'Technologie': 104}
assert get_most_expensive_category(test_data) == ('Technologie', 104)
assert round(calculate_average_expense(test_data), 3) == 37.333
assert rank_expenses(test_data) == [('Clavier', 89), ('Concert', 75), ('Courses Delhaize', 58), ('Train', 35), ('Bowling', 25), ('Fast-food', 19), ('Abonnement logiciel', 15), ('Boulangerie', 12), ('Parking', 8)]
assert get_extreme_expenses(test_data) == (('Clavier', 89), ('Parking', 8))
print("All tests passed !")