"""
    该案例演示了哈希表
"""
class Node:
    """节点类"""
    def __init__(self, key, value,next=None):
        self.key = key
        self.value = value
        self.next = next

class My_HashTable:
    def __init__(self):
        # hash表中元素的个数
        self.__size = 0
        # 数组的初始容量
        self.__capacity = 4
        # 负载因子
        self.__load_factor = 0.7
        # 初始化hash表
        self.__table = [None] * self.__capacity

    @property
    def size(self):
        return self.__size

    def is_empty(self):
        return self.__size == 0

    def display(self):
        """展示哈希表上的所有元素"""
        for i,node in enumerate(self.__table):
            print(f"索引为{i}:",end="")
            current = node
            while current:
                print(f"({current.key},{current.value})->",end="")
                current = current.next
            print("None")

    def __hash(self,key):
        """hash函数，通过该函数，确定放到数组的位置下标"""
        return hash(key) % self.__capacity

    def __grow(self):
        """扩容  为了避免hash值不一致，需要将原有数据重新添加到新的数组中"""
        self.__capacity *= 2
        old_table = self.__table
        self.__table = [None] * self.__capacity

        self.__size = 0

        for node in old_table:
            current = node
            while current:
                self.put(current.key,current.value)
                current = current.next

    def put(self, key, value):
        """向哈希表中添加元素"""
        # 判读是否需要进行扩容
        if self.__size / self.__capacity >= self.__load_factor:
            self.__grow()
        # 通过hash函数计算key对应的数组下标位置
        index = self.__hash(key)
        # 封装一个节点对象
        new_node = Node(key, value)

        if self.__table[index] is None:
            # 如果对应的数组下标位置没有元素，直接将封装的节点对象放到对应位置即可
            self.__table[index] = new_node
        else:
            # 如果对应的数组下标位置有元素，说明出现哈希冲突了，需要对当前位置的链表进行遍历
            current = self.__table[index]
            while current:
                # 如果遍历出来的元素的key和要添加的key相同，放弃添加元素，用新值替换旧值
                if current.key == key:
                    current.value = value
                    return
                if current.next is None:
                    break
                current = current.next
            # 如果遍历出来的元素的key没有和要添加的key相同的，将封装的节点放到链表的末尾
            current.next = new_node

        self.__size += 1

    def remove(self, key):
        """根据key删除对应的键值对"""
        # 根据key获取对应的数组下标位置
        index = self.__hash(key)
        # 获取头结点
        current = self.__table[index]

        # 上一个节点
        prev = None
        while current:
            if current.key == key:
                if prev is None:
                    # 删除的是头结点
                    self.__table[index] = current.next
                else:
                    # 删除的不是头结点
                    prev.next = current.next
                self.__size -= 1
                return True
            prev = current
            current = current.next

        return False

    def get(self, key):
        """根据key获取value"""
        index = self.__hash(key)
        current = self.__table[index]
        while current:
            if current.key == key:
                return current.value
            current = current.next
        return None

    def for_each(self, fn):
        """遍历hash表元素，交给对应的函数进行处理"""
        for node in self.__table:
            current = node
            while current:
                fn(current.key, current.value)
                current = current.next

mh = My_HashTable()
mh.put("a",10)
mh.put("b",20)
mh.put("c",30)
mh.put("d",40)
# mh.remove("a")
# print(mh.get("b"))
# mh.display()

mh.for_each(print)
















