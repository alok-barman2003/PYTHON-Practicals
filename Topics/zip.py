# seq1= [0, 1, 2, 3, 4, 5, 6]
# seq2= [100, 200, 300, 400, 500, 600, 700]

# zipeed= list(zip(seq1, seq2))

# print(zipeed)

# print((0, 100) in zipeed)
# print(0 in zipeed)

# for index, (a, b) in enumerate(zip(seq1, seq2)):
#  .....: print(f"{index}: {a}, {b}")
#  .....:
# 0: foo, one
# 1: bar, two
# 2: baz, three

# aa= ['foo', 'bar', 'barz']
# bb= ['one', 'two', 'three']

# for (a, b) in (aa, bb):
#     print(f" {a}, {b}")  # Wrong way

#-------------------------------------------------------------------------------------

# l= [10, 20, 30, 40, 50]
# for i in reversed(l):
#     print(i)

#-------------------------------------------------------------------------------------

# List Comprehension

# strings = ["a", "as", "bat", "car", "dove", "python"]
# a= [x.upper() for x in strings if len(x) > 2]
# print(a)

#--------------------------------------------------------------------------------------

# Nested List Comprehension

# all_data = [["John", "Emily", "Michael", "Mary", "Steven"],
#              ["Maria", "Juan", "Javier", "Natalia", "Pilar"]]

# names_of_interest = []
# for names in all_data:
#     enough_as = [name for name in names if name.count("a") >= 2]
#     names_of_interest.extend(enough_as)

# print(names_of_interest)

# names_of_interest= [name for names in all_data for name  in names if name.count("a") >=2]

# print(names_of_interest)

#-----------------------------------------------------------------------------------------

# some_tuples = [(1, 2, 3), (4, 5, 6), (7, 8, 9)]

# flattened= [x for tup in some_tuples for x in tup]

# print(flattened)

#------------------------------------------------------------------------------------------

# Nestled List Comprehension inside List Comprehension

inp= [[x for x in tup] for tup in some_tuples]
out:  [[1, 2, 3], [4, 5, 6], [7, 8, 9]]