numrat = [47, 12, 135, 86, 23, 109, 64, 3, 148, 91,
56, 117, 8, 72, 140, 35, 99, 16, 124, 51,
82, 6, 143, 29, 105, 67, 18, 131, 94, 42,
113, 77, 2, 59, 146, 31, 88, 120, 14, 69,
38, 102, 55, 127, 21, 84, 150, 45, 96, 11,
73, 139, 26, 61, 115, 4, 93, 49, 133, 80,
17, 108, 33, 144, 58, 97, 7, 122, 76, 40,
129, 24, 65, 112, 89, 1, 137, 53, 101, 36,
81, 19, 126, 46, 70, 149, 10, 104, 32, 87,
119, 5, 62, 141, 28, 95, 50, 134, 78, 15]
bashk = []
plot_3 = []
plot_11 = []
for i in numrat:
    if i % 3 == 0 and i % 11 == 0:
        bashk.append(i)
    elif i % 3 == 0:
        plot_3.append(i)
    elif i % 11 == 0:
        plot_11.append(i)
print(f"Numrat qe plotpjestohen me te dyja numrat jane {bashk}\n")
print(f"Numrat qe plotpjestohen me 3 jane: {plot_3}\n")
print(f"Numrat qe plotpjestohen me 11 jane: {plot_11}\n") 
shuma_bashk = sum(bashk)
shuma_plot_3 = sum(plot_3)
shuma_plot_11 = sum(plot_11)
print(f"Shuma e numrave qe plotpjestohen me 3 dhe 11 eshte {shuma_bashk}")
print(f"Shuma e numrave qe plotpjestohet me 3 eshte {shuma_plot_3}")
print(f"Shuma e numrave qe plotpjestohet me 11 eshte {shuma_plot_11}")