from typing import Union

NumType = Union[int, float]

def some_expression_with_rounding(a: NumType, b: NumType) -> NumType:
  result = None
  # add your code here

  result = round((12 * a + 25 * b) / (1 + a ** (2 ** b)),2)

  print(result)

  return result
if __name__ == "__main__":
    assert some_expression_with_rounding(0, 0.1)
    assert some_expression_with_rounding(1, 9.85)
    assert some_expression_with_rounding(2, 0)
    assert some_expression_with_rounding(3, 0)
    assert some_expression_with_rounding(4, 8.7)


