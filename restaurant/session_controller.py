from collections.abc import Callable


class SessionController:
    def __init__(self) -> None:
        self.busy = False

    def finalize_order(self, persist: Callable[[], None]) -> bool:
        self.busy = True
        try:
            persist()
        except RuntimeError:
            return False
        self.busy = False
        return True
