




def generate(start, step):

    lists = []
    alls = []
    for i in range(start, start + step):
        lists.append(i)

    alls.extend(lists)
    alls.extend(lists)
    alls.extend(lists)
    print(alls)

if __name__ == "__main__":
    generate(70, 15)