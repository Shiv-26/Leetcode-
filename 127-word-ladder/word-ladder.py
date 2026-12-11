from collections import deque


class Solution(object):

  def ladderLength(self, beginWord, endWord, wordList):
    """
        :type beginWord: str
        :type endWord: str
        :type wordList: List[str]
        :rtype: int
        """
    word_set = set(wordList)
    if endWord not in word_set:
      return 0

    queue = deque([(beginWord, 1)])
    alphabet = "abcdefghijklmnopqrstuvwxyz"

    while queue:
      word, length = queue.popleft()
      if word == endWord:
        return length

      for i in range(len(word)):
        prefix = word[:i]
        suffix = word[i + 1 :]
        for ch in alphabet:
          if ch == word[i]:
            continue
          next_word = prefix + ch + suffix
          if next_word in word_set:
            word_set.remove(next_word)
            queue.append((next_word, length + 1))

    return 0