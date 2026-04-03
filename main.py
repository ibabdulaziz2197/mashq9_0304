# 20
a = ["", "hello", "", "world"]

roy = list(filter(lambda x: x != "", a))
print(roy)


# 21
a = ["hi", "hello", "world", "python"]

roy = list(filter(lambda x: len(x) % 2 == 0, a))
print(roy)

# 22
a = ["java", "python", "javascript", "c++"]

roy = list(filter(lambda x: len(x) > len("python"), a))
print(roy)

# 23
a = ["python", "java", "kotlin", "go"]

roy = list(filter(lambda x: x.endswith('n'), a))
print(roy)

# 24
a = ["abc1", "hello", "test2", "world"]

roy = list(filter(lambda x: any(c.isdigit() for c in x), a))
print(roy)

# 25
a = ["abc", "123", "hello1", "world"]

roy = list(filter(lambda x: x.isalpha(), a))
print(roy)

# 26
a = [None, 1, 2, None, 3, 4]

roy = list(filter(lambda x: x is not None, a))
print(roy)

# 27
a = [True, False, True, False]

roy = list(filter(lambda x: x is True, a))
print(roy)

# 28-m
i = [0, 1, False, 2, "", 3]
print(i)

x = list(filter(lambda a: a, i))
print(x)


# 29-m
i = [1, 2.5, 3, "4", 5]
print(i)

x = list(filter(lambda a: a == int(a), i))
print(x)


# 30-m
i = [1, 2.5, 3, "4", 5]
print(i)

x = list(filter(lambda a: a == float(a), i))
print(x)
