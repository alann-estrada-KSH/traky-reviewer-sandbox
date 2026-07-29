from collections.abc import Callable


class SessionController:
    def __init__(self) -> None:
        self.busy = False

    def finalize_order(self, persist: Callable[[], None]) -> bool:
        self.busy = True
        try:
            persist()
            return True
        except RuntimeError:
            return False
        finally:
            self.busy = False
