numrat = [73, 12, 45, 89, 6, 31, 94, 22,
                58, 17, 81, 3, 66, 39, 100,
                14, 52, 77,
                28, 91, 9, 63,
                35, 48, 2, 86, 19, 70, 41,
                97, 25, 55, 11, 83, 33, 60, 7, 
                92, 46, 16,
                75, 30, 99, 21, 64, 4, 87, 50, 
                13, 68];
shuma_cift = 0 
shuma_tek = 0
numrat_cift = []
numrat_tek = []
for i in numrat:
  if i % 2 == 0:
    numrat_cift.append(i)
    shuma_cift = sum(numrat_cift)
for i in range(0, len(numrat)):
  if i % 2 == 0:
    numrat_tek.append(numrat[i])
    shuma_tek = sum(numrat_tek)
print(shuma_tek)
print(shuma_cift)
print(numrat_cift)
