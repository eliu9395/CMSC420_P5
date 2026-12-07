from __future__ import annotations
from typing import List
import json
import os

# Trie Variant 1
# AI Usage:
# Write details about how you used AI for this project.
#ai was used to get a starting point, and fix bugs to get the correct output.

# The class for a particular node in the tree.
# DO NOT MODIFY!
# This class is used for both types of Node.
# For an internal node the value is None.
# The branches are a list of objects each of which has a 'label' and a 'child',
# the latter is the pointer to the child node.

class Node():
    def  __init__(self,
                  value      : int = None,
                  branches   : List[None] = None):
        self.value      = value
        self.branches   = branches

class Trie():
    def __init__(self,
                 root: Node = None):
         self.root = None

    # DO NOT MODIFY!
    def dump(self):
        def recurse(node,indent):
            if node.value is not None:
                print(f"{indent*' '}  Value: {node.value}")
            #node.branches.sort(key=lambda x:x['label'])
            for b in node.branches:
                if b['label'] == '$':
                    print(f"{indent*' '}  {b['label']} \u2192 {b['child'].value}")
                else:
                    print(f"{indent*' '}  {b['label']} \u2192 Internal Node")
                    recurse(b['child'],indent+2)

        if self.root is not None:
            print('Internal Node Root')
            recurse(self.root,0)
        else:
            print("No Tree!")

    @staticmethod
    def _sort(node):
        node.branches.sort(key=lambda b: b['label'])

    @staticmethod
    def _leaf(value):
        return {'label': '$', 'child': Node(value, [])}

    def insert(self,word,value):
        if self.root is None:
            self.root = Node(None, [])

        node = self.root
        w = word
        while True:
            if w == '':
                for b in node.branches:
                    if b['label'] == '$':
                        b['child'].value = value
                        return
                node.branches.append(self._leaf(value))
                self._sort(node)
                return

            match = None
            for b in node.branches:
                if b['label'] != '$' and b['label'][0] == w[0]:
                    match = b
                    break
            if match is None:
                new_child = Node(None, [self._leaf(value)])
                node.branches.append({'label': w, 'child': new_child})
                self._sort(node)
                return

            label = match['label']
            k = 0
            while k < len(label) and k < len(w) and label[k] == w[k]:
                k += 1

            if k == len(label):
                node = match['child']
                w = w[k:]
                continue

            old_child = match['child']
            mid = Node(None, [{'label': label[k:], 'child': old_child}])
            rest = w[k:]
            if rest == '':
                mid.branches.append(self._leaf(value))
            else:
                mid.branches.append({'label': rest,
                                     'child': Node(None, [self._leaf(value)])})
            self._sort(mid)
            match['label'] = label[:k]
            match['child'] = mid
            return

    def delete(self,word):
        if self.root is None:
            return

        def rec(node,w):
            if w == '':
                node.branches = [b for b in node.branches if b['label'] != '$']
                return
            for b in node.branches:
                lab = b['label']
                if lab != '$' and w.startswith(lab):
                    rec(b['child'], w[len(lab):])
                    c = b['child']
                    if not c.branches:
                        node.branches.remove(b)
                    elif len(c.branches) == 1 and c.branches[0]['label'] != '$':
                        b['label'] = lab + c.branches[0]['label']
                        b['child'] = c.branches[0]['child']
                    return

        rec(self.root, word)
        if not self.root.branches:
            self.root = None


    # Return the value associated to the string.

    def _find_leaf(self,word):
        node = self.root
        w = word
        while node is not None:
            if w == '':
                for b in node.branches:
                    if b['label'] == '$':
                        return b['child']
                return None
            n = None
            for b in node.branches:
                if b['label'] != '$' and w.startswith(b['label']):
                    n = b
                    break
            if n is None:
                return None
            w = w[len(n['label']):]
            node = n['child']
        return None

    def search(self,word):
        leaf = self._find_leaf(word)
        return leaf.value if leaf else None

    # Return something else about the string.

    def data(self,word):
        node = self.root
        w = word
        out = []
        while node is not None:
            if w == '':
                for b in node.branches:
                    if b['label'] == '$':
                        return ''.join(out)
                return None
            n = None
            for b in node.branches:
                if b['label'] != '$' and w.startswith(b['label']):
                    n = b
                    break
            if n is None:
                return None
            out.append(n['label'][-1])
            w = w[len(n['label']):]
            node = n['child']
        return None
