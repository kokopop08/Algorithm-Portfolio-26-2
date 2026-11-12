# 1. 트리 노드 클래스 정의
class TreeNode:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None


def tree_to_array(root):
    if root is None:
        return []

    array = []
    queue = [(root, 0)]

    while queue:
        node, index = queue.pop(0)

        if index >= len(array):
            array.extend([None] * (index - len(array) + 1))

        array[index] = node.key

        if node.left:
            queue.append((node.left, 2 * index + 1))
        if node.right:
            queue.append((node.right, 2 * index + 2))

    return array


# 2. 테스트용 트리 생성 (예시)
#       1
#      / \
#     2   3
#    /
#   4
binary_tree_root = TreeNode(1)
binary_tree_root.left = TreeNode(2)
binary_tree_root.right = TreeNode(3)
binary_tree_root.left.left = TreeNode(4)

# 3. 함수 실행 및 출력
array_representation = tree_to_array(binary_tree_root)
print(array_representation)