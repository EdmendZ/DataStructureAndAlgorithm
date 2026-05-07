"""
    该案例演示了链表数据结构
"""
class Node:
    """节点类"""
    def __init__(self, data,next=None):
        self.data = data
        self.next = next

class My_LinkedList:
    """链表类"""
    def __init__(self):
        # 链表的头结点
        self.__head = None
        # 链表中元素的个数
        self.__size = 0

    @property
    def size(self):
        return self.__size

    def is_empty(self):
        return self.__size == 0

    def __str__(self):
        res_list = []
        # 遍历链表上的所有元素
        current = self.__head
        while current:
            res_list.append(str(current.data))
            current = current.next
        return "->".join(res_list)


    def insert(self,index,item):
        """向链表指定的位置添加元素"""
        if index < 0 or index > self.__size:
            raise IndexError("index out of range")

        # 判断添加的是否是头结点
        if index == 0:
            # 添加的是头结点
            self.__head = Node(item,self.__head)
        else:
            # 添加的不是头结点
            # **重要** 找到要添加的节点的上一个节点
            node = self.__head
            for i in range(index - 1):
                node = node.next

            node.next = Node(item,node.next)
        self.__size += 1

    def append(self,item):
        self.insert(self.__size,item)

    def remove(self,index):
        """从链表指定的下标位置删除元素"""
        if index < 0 or index > self.__size:
            raise IndexError("index out of range")

        # 判断删除的是否是头结点
        if index == 0:
            # 删除的是头结点
            self.__head = self.__head.next
        else:
            # 删除的是非头结点
            # 先找到要删除的节点的上一个节点
            node = self.__head
            for i in range(index - 1):
                node = node.next
            node.next = node.next.next
        self.__size -= 1


    def set(self,index,item):
        """对链表指定位置的元素进行修改"""
        if index < 0 or index > self.__size:
            raise IndexError("index out of range")
        node = self.__head
        for i in range(index):
            node = node.next
        node.data = item

    def get(self,index):
        """获取链表指定位置的元素"""
        if index < 0 or index > self.__size:
            raise IndexError("index out of range")
        node = self.__head
        for i in range(index):
            node = node.next
        return node.data

    # def find(self, item):
    #     """查找元素是否存在"""
    #     node = self.__head
    #     while node:
    #         if node.data == item:
    #             return True
    #         node = node.next
    #     return False

    def find(self, item):
        """查找元素在链表上第一次出现的下标"""
        node = self.__head
        for i in range(self.__size):
            if node.data == item:
                return i
            node = node.next
        return -1


    def for_each(self,func):
        """遍历链表，将遍历出来的元素交给传递的函数进行处理"""
        current = self.__head
        while current:
            func(current.data)
            current = current.next

ml = My_LinkedList()
ml.insert(0,10)
ml.insert(1,20)
ml.insert(2,30)
ml.insert(3,40)
# ml.append(50)
# ml.remove(2)
# ml.set(2,300)
print(ml.find(30))
print(ml.get(2))
print(ml)
# ml.for_each(print)