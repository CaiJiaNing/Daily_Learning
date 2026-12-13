from Queue1 import Queue

def hot_potato(name_list, num):
    q = Queue()

    for name in name_list:
        q.enqueue(name)

    print(q.items)
    
    while q.size() > 1:
        for i in range(num):
            q.enqueue(q.dequeue())
        q.dequeue()
        print(q.items)

    return q.dequeue()

if __name__ == "__main__":
    names = ["Bill", "David", "Susan", "Jane", "Kent", "Brad"]
    num = 7
    print(f"The winner is: {hot_potato(names, num)}")