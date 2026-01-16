# Assinatura: Allan da costa araujo
# Controlador da interface: carrega o arquivo .ui, conecta sinais e
# integra o módulo de cálculo para apresentar o resultado no txtResultado.
# Assinatura: Allan da costa araujo

from pathlib import Path
import sys
from PyQt5 import QtWidgets, QtGui, QtCore, uic

from src.calculo.icms import calcular_icms, montar_texto_resultado


class MainWindow(QtWidgets.QMainWindow):
    """
    Janela principal que controla a UI gerada no Qt Designer.
    Responsável por ler os inputs, executar o cálculo e exibir o resultado.
    """

    def __init__(self, parent=None):
        super().__init__(parent)

        ui_path = self._res("src", "visual", "TelaPrincipal.ui")
        uic.loadUi(str(ui_path), self)

        # Define tema padrão após carregar a UI
        self.setStyleSheet(self._style_dark())

        # Ícone do botão Calcular, garantindo caminho válido em dev e no executável
        icon_calc = self._res("src", "visual", "icons", "calculator.svg")
        if Path(icon_calc).exists():
            self.btnCalcular.setIcon(QtGui.QIcon(str(icon_calc)))

        # Conexões dos botões
        self.btnCalcular.clicked.connect(self.on_calcular)
        if hasattr(self, "btnTema"):
            self.btnTema.toggled.connect(self.on_toggle_tema)
        if hasattr(self, "cbSobrepor"):
            self.cbSobrepor.toggled.connect(self.on_toggle_sobrepor)
        if hasattr(self, "cbArredondar"):
            self.cbArredondar.toggled.connect(self.on_toggle_arredondar)

        # Atalho de teclado: F1 executa cálculo
        self._shortcut_f1 = QtWidgets.QShortcut(QtGui.QKeySequence("F1"), self)
        self._shortcut_f1.activated.connect(self.on_calcular)

    def on_toggle_tema(self, checked: bool):
        """
        Alterna a propriedade 'theme' do MainWindow entre 'light' (quando marcado)
        e 'dark' (quando desmarcado). Também troca o ícone do botão conforme
        os arquivos especificados pelo usuário.
        """
        if checked:
            self.setStyleSheet(self._style_light())
        else:
            self.setStyleSheet(self._style_dark())

        # Atualiza ícone do botão de tema
        icone_claro = Path(self._res("src", "visual", "icons", "claro.png"))
        icone_escuro = Path(self._res("src", "visual", "icons", "escuro.png"))
        # Fallback para SVG caso PNG não exista
        icone_svg_claro = Path(self._res("src", "visual", "icons", "sun.svg"))
        icone_svg_escuro = Path(self._res("src", "visual", "icons", "moon.svg"))

        if checked:
            # Tema claro ativo
            if icone_claro.exists():
                self.btnTema.setIcon(QtGui.QIcon(str(icone_claro)))
            else:
                self.btnTema.setIcon(QtGui.QIcon(str(icone_svg_claro)))
        else:
            # Tema escuro ativo
            if icone_escuro.exists():
                self.btnTema.setIcon(QtGui.QIcon(str(icone_escuro)))
            else:
                self.btnTema.setIcon(QtGui.QIcon(str(icone_svg_escuro)))

    def on_toggle_sobrepor(self, checked: bool):
        """
        Mantém a janela sempre por cima quando marcado (WindowStaysOnTopHint).
        """
        flags = self.windowFlags()
        if checked:
            flags |= QtCore.Qt.WindowStaysOnTopHint
        else:
            flags &= ~QtCore.Qt.WindowStaysOnTopHint
        self.setWindowFlags(flags)
        self.show()

    def on_toggle_arredondar(self, checked: bool):
        """
        Método placeholder para reagir ao arredondamento (se precisar ação imediata).
        Atualmente o arredondamento é aplicado no cálculo; manter para extensão futura.
        """
        pass

    def on_calcular(self):
        """
        Lê os valores da tela, executa o cálculo no módulo 'calculo.icms'
        e escreve o resultado formatado no txtResultado.
        """
        valor = float(self.inputValor.value())
        aliquota = float(self.inputAliquota.value())
        reducao = float(self.inputReducao.value())
        desconto = float(self.inputDesconto.value())
        sobrepor = bool(self.cbSobrepor.isChecked())
        arredondar = bool(self.cbArredondar.isChecked())

        dados = calcular_icms(
            valor_produto=valor,
            aliquota_percentual=aliquota,
            reducao_percentual=reducao,
            desconto_percentual=desconto,
            sobrepor=sobrepor,
            arredondar=arredondar,
        )
        texto = montar_texto_resultado(dados, reducao)
        self.txtResultado.setPlainText(texto)

    def _res(self, *parts) -> Path:
        """
        Resolve caminho de recurso tanto em desenvolvimento quanto dentro do executável PyInstaller.
        """
        base = Path(getattr(sys, "_MEIPASS", Path(__file__).resolve().parents[2]))
        return base.joinpath(*parts)

    def _style_dark(self) -> str:
        """
        Retorna o stylesheet para tema escuro.
        """
        return """
        QWidget { background-color: #0b1020; color: #e5e7eb; font-family: 'Segoe UI'; font-size: 10pt; }
        QFrame#Card { background-color: #111827; border: 1px solid #1f2937; border-radius: 12px; }
        QLineEdit, QDoubleSpinBox, QTextEdit { background: #0f172a; border: 1px solid #374151; border-radius: 8px; padding: 6px; color: #e5e7eb; }
        QLineEdit:focus, QDoubleSpinBox:focus, QTextEdit:focus { border: 1px solid #60a5fa; }
        QPushButton { background-color: #3b82f6; color: white; border: none; border-radius: 8px; padding: 8px 18px; font-weight: 600; }
        QPushButton:hover { background-color: #2563eb; }
        QPushButton:pressed { background-color: #1d4ed8; }
        QCheckBox { spacing: 8px; }
        QCheckBox::indicator { width: 18px; height: 18px; border-radius: 4px; border: 1px solid #374151; background: #0f172a; }
        QCheckBox::indicator:checked { background: #3b82f6; border: 1px solid #60a5fa; }
        """

    def _style_light(self) -> str:
        """
        Retorna o stylesheet para tema claro.
        """
        return """
        QWidget { background-color: #f9fafb; color: #111827; font-family: 'Segoe UI'; font-size: 10pt; }
        QFrame#Card { background-color: #ffffff; border: 1px solid #e5e7eb; border-radius: 12px; }
        QLineEdit, QDoubleSpinBox, QTextEdit { background: #ffffff; border: 1px solid #cbd5e1; border-radius: 8px; padding: 6px; color: #111827; }
        QLineEdit:focus, QDoubleSpinBox:focus, QTextEdit:focus { border: 1px solid #3b82f6; }
        QPushButton { background-color: #3b82f6; color: white; border: none; border-radius: 8px; padding: 8px 18px; font-weight: 600; }
        QPushButton:hover { background-color: #2563eb; }
        QPushButton:pressed { background-color: #1d4ed8; }
        QCheckBox { spacing: 8px; }
        QCheckBox::indicator { width: 18px; height: 18px; border-radius: 4px; border: 1px solid #cbd5e1; background: #ffffff; }
        QCheckBox::indicator:checked { background: #3b82f6; border: 1px solid #60a5fa; }
        """


# Assinatura (meio do arquivo): Allan da costa araujo
# Data de criação: 16/01/2026
# Assinatura (final do arquivo): Allan da costa araujo

