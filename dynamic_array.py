import ctypes


class dynamicarray:

    def __init__(self):
        self.n = 0
        self.capacity = 1
        self.A = self.__make_array(self.capacity)

    def __len__(self):
        return self.n

    def clear(self):
        self.n = 0
        self.capacity = 1
        self.A = self.__make_array(self.capacity)

    def __str__(self):
        result = ""

        for i in range(self.n):
            result = result+str(self.A[i])+","

        return "["+result[:-1]+"]"

    def index_item(self, item):
        for j in range(self.n):
            if self.A[j] == item:
                return j
        return f"{item} is not in the array"

    def pop(self):

        if self.n == 0:
            return f"pop operation is failed because array is empty"

        print(self.A[self.n-1])
        self.n = self.n-1

    def find(self, index):

        for j in range(self.n):
            if j == index:
                return self.A[j]

        return f"{index} is out of array"

    def insert(self, item, index):
        if index < 0 and index > self.n:
            return f"{index} is invalid"

        if self.n == self.capacity:
            self.__resize(self.capacity*2)

        for i in range(self.n, index, -1):
            self.A[i] = self.A[i-1]

        self.A[index] = item

        self.n = self.n+1

    def delete(self, index):
        if index < 0 or index >= self.n:
            return f"{index} is out of array"

        removed = self.A[index]
        for i in range(index, self.n-1):
            self.A[i] = self.A[i+1]

        # clear last slot and decrease count
        self.A[self.n-1] = None
        self.n = self.n-1
        return removed

    def remove(self, item):
        index = self.index_item(item)
        if isinstance(index, str):
            return index
        return self.delete(index)

    def sort(self):
        for i in range(self.n):
            for j in range(0, self.n-i-1):
                if self.A[j] > self.A[j+1]:
                    self.A[j], self.A[j+1] = self.A[j+1], self.A[j]

        return self.A

    def min(self):
        for i in range(self.n):
            for j in range(1, self.n):
                if self.A[i] < self.A[j]:
                    return self.A[i]

    def max(self):
        for i in range(self.n):
            for j in range(1, self.n):
                if self.A[i] > self.A[j]:
                    return self.A[i]

    def sum(self):
        result = 0
        for i in range(self.n):
            result = result+self.A[i]

        return result

    def extend(self, item):
        if self.n == self.capacity:
            self.__resize(self.capacity*2)

        self.A[self.n] = item
        self.n = self.n+1

    def append(self, item):
        if self.n == self.capacity:
            self.__resize(self.capacity*2)

        self.A[self.n] = item
        self.n = self.n+1

    def __resize(self, new_cap):
        B = self.__make_array(new_cap)
        self.capacity = new_cap

        for i in range(self.n):
            B[i] = self.A[i]

        self.A = B

    def __make_array(self, new_cap):
        return (new_cap*ctypes.py_object)()


D = dynamicarray()

list = [10, 2, 4, 3, 7, 9]

for j in range(len(list)):
    D.append(list[j])

print(len(D))
print(D)

D.clear()
print(D)

list = [10, 2, 4, 3, 7, 9]

for j in range(len(list)):
    D.append(list[j])
print(D)

print(D.index_item(12))
print(D.index_item(10))

D.pop()
print(D)
print(D.find(1))
print(D.find(2))

D.insert(14, 1)
print(D)

print(D.delete(1))
print(D)

print(D.remove(4))
print(D)

# D.sort()
# print(D)
print(D.min())
print(D.max())
print(D.sum())
D.extend(14)
print(D)
