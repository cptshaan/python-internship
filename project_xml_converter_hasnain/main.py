import logging

from gui.main_window import App

if __name__ == "__main__":
    logging.basicConfig(filename="converter.log", level=logging.ERROR,
                        format="%(asctime)s %(levelname)s %(message)s")
    App().mainloop()
