from Model.Model import CurrencyModel
from View.View import CurrencyView
from Controller.Controller import CurrencyController

if __name__ == "__main__":
    model = CurrencyModel()
    view = CurrencyView()
    controller = CurrencyController(model, view)
    view.mainloop()