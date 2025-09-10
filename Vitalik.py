a = [2,15,50,13,4,7,9,30,43,21]
b = ['apple','melon', 'orange', 'kiwi', 'melon' 'pineapple', 'peach', 'pear', 'banana', 'grape']
a_sorted = sorted(a)
b_sorted = sorted(b)
main_sorted = a_sorted + b_sorted
even = [x for x in a_sorted if x % 2 == 0]
caps = [x.upper() for x in b_sorted]
print("Список а (числа):", a)
print("Cпиcок b (слова):", b)
print("Bідсортований список (int +str):", main_sorted)
print("Числа кратні 2:", even)
print("Слова капсом:", caps)
