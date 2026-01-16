# Assinatura: Allan da costa araujo
# Ponto de entrada da aplicação: inicializa o Qt e exibe a janela principal.
# Assinatura: Allan da costa araujo

import sys
from pathlib import Path
from PyQt5 import QtWidgets

# Fallback para permitir execução direta do arquivo:
# adiciona o diretório raiz do projeto ao sys.path e então importa.
try:
    from src.main.ui_controller import MainWindow
except ModuleNotFoundError:
    raiz_projeto = Path(__file__).resolve().parents[2]
    sys.path.append(str(raiz_projeto))
    from src.main.ui_controller import MainWindow


def main():
    """
    Inicializa QApplication, cria a MainWindow e inicia o loop de eventos.
    """
    app = QtWidgets.QApplication(sys.argv)
    win = MainWindow()
    win.show()
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()

# Assinatura (meio do arquivo): Allan da costa araujo
# Data de criação: 16/01/2026
# Assinatura (final do arquivo): Allan da costa araujo

