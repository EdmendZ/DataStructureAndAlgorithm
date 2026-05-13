"""
    该案例演示了二叉搜索树
"""
from collections import deque


class Node:
    """二叉树上的节点类"""
    def __init__(self,data,left=None,right=None):
        self.data=data
        self.left=left
        self.right=right

class My_BST:
    def __init__(self):
        # 根节点
        self.__root = None
        # 树中元素的个数
        self.__size = 0

    @property
    def size(self):
        """返回树中节点的个数"""
        return self.__size

    def is_empty(self):
        """判断树是否为空"""
        return self.__size == 0

    def print_tree(self):
        """打印树的结构"""

        # 先得到树的层数
        def get_layer(node):
            """递归计算树的层数"""
            if node is None:
                return 0
            else:
                left_depth = get_layer(node.left)
                right_depth = get_layer(node.right)
                return max(left_depth, right_depth) + 1

        layer = get_layer(self.__root)

        # 层序遍历并打印
        queue = deque([(self.__root, 1)])
        current_level = 1
        while queue:
            node, level = queue.popleft()
            if level > current_level:
                print()
                current_level += 1
            if node:
                print(f"{node.data:^{20 * layer // 2 ** (level - 1)}}", end="")
            else:
                print(f"{"N":^{20 * layer // 2 ** (level - 1)}}", end="")
            if level < layer:
                if node:
                    queue.append((node.left, level + 1))
                    queue.append((node.right, level + 1))
                else:
                    queue.append((None, level + 1))
                    queue.append((None, level + 1))
        print()

    def search(self,item):
        """查找节点是否存在"""
        return self.__search_pos(item)[0] is not None

    def __search_pos(self, item):
        """找到当前节点以及对应的父节点"""
        current = self.__root
        parent = None
        while current:
            if current.data == item:
                break
            parent = current
            current = current.left if item < current.data else current.right
        return current,parent

    def add(self,item):
        """向树上添加元素"""
        # 调用查找方法，判断树上是否已经存在该节点
        current,parent = self.__search_pos(item)
        if current:
            # 如果当前树上已经存在该节点，直接返回
            return

        new_node = Node(item)
        if self.is_empty():
            # 如果树为空,将该节点作为树的树根
            self.__root = new_node
        else:
            # 如果树为空,将该节点放到对应的父节点下
            if item < parent.data:
                parent.left = new_node
            else:
                parent.right = new_node
        self.__size += 1


    def remove(self,item):
        """从树上删除元素"""
        # 判断树上是否存在当前元素
        current,parent = self.__search_pos(item)
        if current is None:
            # 如果树上没有这个节点，放弃删除操作
            return

        if current.left is None and current.right is None:
            # 删除的目标节点子节点数量是0
            # 判断删除的是不是根节点
            if parent is None:
                # 删除的是根节点
                self.__root = None
            else:
                # 删除的不是根节点
                if parent.left == current:
                    parent.left = None
                else:
                    parent.right = None
        elif current.left is None or current.right is None:
            # 删除的目标节点子节点数量是1
            # 获取子节点
            child = current.left if current.left else current.right

            # 判断删除的是不是根节点
            if parent is None:
                # 删除的是根节点
                self.__root = child
            else:
                # 删除的不是根节点
                if parent.left == current:
                    parent.left = child
                else:
                    parent.right = child
        else:
            # 删除的目标节点子节点数量是2
            # 找到中序后继（右子树中最小的节点）
            successor = self.__get_min(current.right)
            # 获取节点对应的值
            successor_data = successor.data
            self.remove(successor_data)
            self.__size += 1
            current.data = successor_data

        self.__size -= 1

    def remove1(self,item):
        """从树上删除元素"""
        # 判断树上是否存在当前元素
        current,parent = self.__search_pos(item)
        if current is None:
            # 如果树上没有这个节点，放弃删除操作
            return

        if current.left is None and current.right is None:
            # 删除的目标节点子节点数量是0
            # 判断删除的是不是根节点
            if parent is None:
                # 删除的是根节点
                self.__root = None
            else:
                # 删除的不是根节点
                if parent.left == current:
                    parent.left = None
                else:
                    parent.right = None
        elif current.left is None or current.right is None:
            # 删除的目标节点子节点数量是1
            # 获取子节点
            child = current.left if current.left else current.right

            # 判断删除的是不是根节点
            if parent is None:
                # 删除的是根节点
                self.__root = child
            else:
                # 删除的不是根节点
                if parent.left == current:
                    parent.left = child
                else:
                    parent.right = child
        else:
            # 删除的目标节点子节点数量是2
            # 找到中序后继（右子树中最小的节点）
            successor = self.__get_max(current.left)
            # 获取节点对应的值
            successor_data = successor.data
            self.remove(successor_data)
            self.__size += 1
            current.data = successor_data

        self.__size -= 1


    def __get_min(self, node):
        """获取当前树的最小值"""
        current = node
        while current.left:
            current = current.left
        return current

    def __get_max(self, node):
        """获取当前树的最大值"""
        current = node
        while current.right:
            current = current.right
        return current

    def for_each(self,func,order="inorder"):
        """遍历树节点"""
        match order:
            case "inorder":
                self.__inorder_traversal(func)
            case "preorder":
                self.__preorder_traversal(func)
            case "postorder":
                self.__postorder_traversal(func)
            case "levelorder":
                self.__levelorder_traversal(func)

    def __inorder_traversal(self, func):
        """中序遍历"""
        def inorder(node):
            if node:
                inorder(node.left)
                func(node.data)
                inorder(node.right)
        inorder(self.__root)

    def __preorder_traversal(self, func):
        """前序遍历"""
        def preorder(node):
            if node:
                func(node.data)
                preorder(node.left)
                preorder(node.right)
        preorder(self.__root)

    def __postorder_traversal(self, func):
        """深度优先搜索：后序遍历"""
        def postorder(node):
            if node:
                postorder(node.left)
                postorder(node.right)
                func(node.data)
        postorder(self.__root)

    def __levelorder_traversal(self, func):
        queue = deque()
        # 向队列中放入树根
        queue.append(self.__root)
        while queue:
            node = queue.popleft()
            func(node.data)
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)
    

bst = My_BST()
bst.add(3)
bst.add(1)
bst.add(6)
bst.add(2)
bst.add(5)
bst.print_tree()
print("=== remove 3 and replaced by left max child ===")
# bst.remove(2)
# bst.remove(1)
bst.remove1(3)
# bst.print_tree()
# bst.for_each(print)
bst.print_tree()
print("=== preorder ===")
bst.for_each(print,order="preorder")
print("=== inorder ===")
bst.for_each(print,order="inorder")
print("=== postorder ===")
bst.for_each(print,order="postorder")
print("=== levelorder ===")
bst.for_each(print,order="levelorder")



