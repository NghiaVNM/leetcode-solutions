class Solution:
  def mostCommonWord(self, paragraph: str, banned: list[str]) -> str:
    banned = set(banned)

    words = re.findall(r'[a-z]+', paragraph.lower())
    counter = Counter(words)

    return max(
      (word for word in counter if word not in banned),
      key=counter.get
    )