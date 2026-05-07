"""
    该案例演示了队列的实现
"""
class Node:
    def __init__(self, data,next=None):
        self.data = data
        self.next = next

class My_Queue:
    def __init__(self):
        self.__head = None
        self.__tail = None
        self.__size = 0

    @property
    def size(self):
        return self.__size

    def is_empty(self):
        return self.__size == 0


    def enqueue(self,item):
        """入队"""
        new_node = Node(item)
        if self.is_empty():
            self.__head = new_node
            self.__tail = new_node
        else:
            self.__tail.next = new_node
            self.__tail = new_node

        self.__size += 1

    def dequeue(self):
        if self.is_empty():
            raise Exception("队列为空")

        res = self.__head.data
        self.__head = self.__head.next
        self.__size -= 1
        return res


mq = My_Queue()
mq.enqueue(10)
mq.enqueue(20)
mq.enqueue(30)

print(mq.dequeue())
print(mq.dequeue())
print(mq.dequeue())
