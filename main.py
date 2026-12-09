              from random import randrange
        from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.core.window import Window


class GatoApp(App):
    def build(self):
        self.title = "Juego del Gato"
        Window.clearcolor = (0.08, 0.08, 0.1, 1)

        self.board = [
            ['1', '2', '3'],
            ['4', 'X', '6'],
            ['7', '8', '9']
        ]
        self.botones = {}

        raiz = BoxLayout(orientation='vertical', padding=24, spacing=18)

        self.estado = Label(
            text="Tu turno (O). Toca una casilla libre",
            font_size='24sp',
            bold=True,
            color=(1, 1, 1, 1),
            size_hint=(1, 0.18),
            halign='center',
            valign='middle'
        )
        self.estado.bind(size=self.estado.setter('text_size'))
        raiz.add_widget(self.estado)

        cuadricula = GridLayout(cols=3, spacing=12, size_hint=(1, 0.64))
        for fila in range(3):
            for col in range(3):
                valor = self.board[fila][col]
                es_x = (valor == 'X')

                btn = Button(
                    text='X' if es_x else '',
                    font_size='52sp',
                    bold=True,
                    disabled=es_x,
                    background_normal='',
                    background_color=(0.75, 0.2, 0.2, 1) if es_x else (0.18, 0.22, 0.28, 1),
                    color=(1, 1, 1, 1),
                    disabled_color=(1, 1, 1, 1)
                )
                self.actualizar_accesibilidad(btn, fila, col, valor)

                btn.bind(on_press=lambda instancia, r=fila, c=col: self.enter_move(r, c))
                self.botones[(fila, col)] = btn
                cuadricula.add_widget(btn)

        raiz.add_widget(cuadricula)

        btn_reiniciar = Button(
            text="Nueva partida",
            font_size='22sp',
            bold=True,
            size_hint=(1, 0.18),
            background_normal='',
            background_color=(0.12, 0.55, 0.35, 1),
            color=(1, 1, 1, 1)
        )
        btn_reiniciar.bind(on_press=self.reiniciar_juego)
        raiz.add_widget(btn_reiniciar)

        return raiz

    def actualizar_accesibilidad(self, boton, fila, col, valor):
        posicion = f"Fila {fila + 1}, columna {col + 1}"
        if valor == 'X':
            boton.accessibility_text = f"{posicion}, ocupada por X"
        elif valor == 'O':
            boton.accessibility_text = f"{posicion}, ocupada por O"
        else:
            boton.accessibility_text = f"{posicion}, disponible"

    def make_list_of_free_fields(self):
        free = []
        for row in range(3):
            for col in range(3):
                if self.board[row][col] not in ['O', 'X']:
                    free.append((row, col))
        return free

    def victory_for(self, sign):
        for rc in range(3):
            if (self.board[rc][0] == sign and
                    self.board[rc][1] == sign and
                    self.board[rc][2] == sign):
                return True
            if (self.board[0][rc] == sign and
                    self.board[1][rc] == sign and
                    self.board[2][rc] == sign):
                return True

        if (self.board[0][0] == sign and
                self.board[1][1] == sign and
                self.board[2][2] == sign):
            return True
        if (self.board[0][2] == sign and
                self.board[1][1] == sign and
                self.board[2][0] == sign):
            return True

        return False

    def enter_move(self, row, col):
        if self.board[row][col] in ['O', 'X']:
            return

        self.board[row][col] = 'O'
        btn = self.botones[(row, col)]
        btn.text = 'O'
        btn.background_color = (0.15, 0.45, 0.85, 1)
        btn.disabled = True
        self.actualizar_accesibilidad(btn, row, col, 'O')

        if self.victory_for('O'):
            self.estado.text = "¡Has ganado la partida!"
            self.bloquear_tablero()
            return

        if len(self.make_list_of_free_fields()) == 0:
            self.estado.text = "¡Empate! No quedan casillas"
            return

        self.draw_move()

    def draw_move(self):
        free = self.make_list_of_free_fields()
        cnt = len(free)
        if cnt > 0:
            this = randrange(cnt)
            row, col = free[this]
            self.board[row][col] = 'X'

            btn = self.botones[(row, col)]
            btn.text = 'X'
            btn.background_color = (0.75, 0.2, 0.2, 1)
            btn.disabled = True
            self.actualizar_accesibilidad(btn, row, col, 'X')

            if self.victory_for('X'):
                self.estado.text = "La máquina ha ganado"
                self.bloquear_tablero()
            elif len(self.make_list_of_free_fields()) == 0:
                self.estado.text = "¡Empate! No quedan casillas"
            else:
                self.estado.text = f"Máquina jugó en fila {row + 1}, col {col + 1}. Tu turno (O)"

    def bloquear_tablero(self):
        for btn in self.botones.values():
            btn.disabled = True

    def reiniciar_juego(self, *args):
        self.board = [
            ['1', '2', '3'],
            ['4', 'X', '6'],
            ['7', '8', '9']
        ]
        self.estado.text = "Tu turno (O). Toca una casilla libre"
        for fila in range(3):
            for col in range(3):
                valor = self.board[fila][col]
                es_x = (valor == 'X')
                btn = self.botones[(fila, col)]
                btn.text = 'X' if es_x else ''
                btn.disabled = es_x
                btn.background_color = (0.75, 0.2, 0.2, 1) if es_x else (0.18, 0.22, 0.28, 1)
                self.actualizar_accesibilidad(btn, fila, col, valor)


if __name__ == '__main__':
    GatoApp().run()
