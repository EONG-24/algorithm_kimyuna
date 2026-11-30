
def fix_tree(self, node):
    while node.parent and node.parent.color == 'R':
        uncle = self.get_sibling(node.parent)

        # case 1
        if uncle.color == 'R':
            node.parent.color = 'B'
            uncle.color = 'B'
            node.parent.parent.color = 'R'
            node = node.parent.parent

        else:
            if node.parent == node.parent.parent.left:
                # case 2-1
                if node == node.parent.right:
                    node = node.parent
                    self.rotate_left(node)

                # case 2-2
                node.parent.color = 'B'
                node.parent.parent.color = 'R'
                self.rotate_right(node.parent.parent)

            else:
                # case 2-3
                if node == node.parent.left:
                    node = node.parent
                    self.rotate_right(node)

                # case 2-4
                node.parent.color = 'B'
                node.parent.parent.color = 'R'
                self.rotate_left(node.parent.parent)

    self.root.color = 'B'


while x != self.root and x.color == 'B':
    if x == x.parent.left:
        w = x.parent.right

        if w.color == 'R':
            w.color = 'B'
            x.parent.color = 'R'
            self.rotate_left(x.parent)
            w = x.parent.right

        if w.left.color == 'B' and w.right.color == 'B':
            w.color = 'R'
            x = x.parent
        else:
            if w.right.color == 'B':
                w.left.color = 'B'
                w.color = 'R'
                self.rotate_right(w)
                w = x.parent.right

            w.color = x.parent.color
            x.parent.color = 'B'
            w.right.color = 'B'
            self.rotate_left(x.parent)
            x = self.root
    else:
        w = x.parent.left

        if w.color == 'R':
            w.color = 'B'
            x.parent.color = 'R'
            self.rotate_right(x.parent)
            w = x.parent.left

        if w.right.color == 'B' and w.left.color == 'B':
            w.color = 'R'
            x = x.parent
        else:
            if w.left.color == 'B':
                w.right.color = 'B'
                w.color = 'R'
                self.rotate_left(w)
                w = x.parent.left

            w.color = x.parent.color
            x.parent.color = 'B'
            w.left.color = 'B'
            self.rotate_right(x.parent)
            x = self.root

