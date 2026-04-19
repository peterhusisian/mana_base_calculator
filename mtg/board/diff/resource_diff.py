from typing import TypeVar

from mtg.board.diff.diff_operation import DiffOperation

'''
T represents the way that the diff is being represented. For example, if a list were being edited
'''
T = TypeVar('T')

class ResourceDiff[T]:

    def __init__(self, diff_op: DiffOperation, resource_difference: T) -> None:
        self.__diff_op: DiffOperation = diff_op
        self.__resource_diff: T = resource_difference

    def diff_op(self) -> DiffOperation:
        return self.__diff_op

    def resource_diff(self) -> T:
        return self.__resource_diff