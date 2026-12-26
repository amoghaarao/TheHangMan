import random
from pathlib import Path

from kivy.app import App
from kivy.metrics import dp
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.popup import Popup
from kivy.core.window import Window
from kivy.utils import get_color_from_hex

MAX_WRONG = 10
BG = get_color_from_hex('#101827')
PANEL = get_color_from_hex('#1d2a3d')
ACCENT = get_color_from_hex('#38bdf8')
TEXT = get_color_from_hex('#f8fafc')
MUTED = get_color_from_hex('#a8b6c8')

class HangmanGame(App):
    def build(self):
        self.title = 'The Hangman'
        Window.clearcolor = BG
        self.words = self.load_words()
        self.root_box = BoxLayout(orientation='vertical', padding=dp(18), spacing=dp(10))
        with self.root_box.canvas.before:
            pass
        header = Label(text='THE HANGMAN', font_size='28sp', bold=True, color=ACCENT, size_hint_y=None, height=dp(48))
        self.root_box.add_widget(header)
        self.status = Label(text='Guess the hidden word', color=MUTED, font_size='16sp', size_hint_y=None, height=dp(30))
        self.root_box.add_widget(self.status)
        self.drawing = Label(text='', font_name='RobotoMono-Regular', font_size='23sp', color=TEXT, size_hint_y=0.24)
        self.root_box.add_widget(self.drawing)
        self.word_label = Label(text='', font_size='28sp', bold=True, color=TEXT, size_hint_y=None, height=dp(58))
        self.root_box.add_widget(self.word_label)
        self.used_label = Label(text='Letters used: —', color=MUTED, font_size='14sp', size_hint_y=None, height=dp(28))
        self.root_box.add_widget(self.used_label)
        self.keyboard = GridLayout(cols=7, spacing=dp(6), size_hint_y=0.34)
        self.root_box.add_widget(self.keyboard)
        actions = BoxLayout(size_hint_y=None, height=dp(48), spacing=dp(8))
        self.hint_btn = Button(text='HINT (costs 1 chance)', background_normal='', background_color=get_color_from_hex('#7c3aed'), color=TEXT)
        self.hint_btn.bind(on_release=lambda *_: self.give_hint())
        new_btn = Button(text='NEW GAME', background_normal='', background_color=get_color_from_hex('#0e7490'), color=TEXT)
        new_btn.bind(on_release=lambda *_: self.new_game())
        actions.add_widget(self.hint_btn); actions.add_widget(new_btn)
        self.root_box.add_widget(actions)
        self.new_game()
        return self.root_box

    def load_words(self):
        path = Path(__file__).with_name('words.txt')
        try:
            raw = path.read_text(encoding='utf-8').splitlines()
        except OSError:
            raw = ['python', 'mechanical', 'engineering', 'computer', 'science']
        cleaned = [w.strip().lower() for w in raw if w.strip().isalpha() and len(w.strip()) >= 3]
        return cleaned or ['python', 'hangman', 'game']

    def new_game(self, *_):
        self.answer = random.choice(self.words)
        self.revealed = set()
        self.used = set()
        self.wrong = 0
        # Keep the original game's opening reveal for words longer than three letters.
        if len(self.answer) > 3:
            self.revealed.add(random.choice(self.answer))
        self.finished = False
        self.refresh()
        self.make_keyboard()

    def make_keyboard(self):
        self.keyboard.clear_widgets()
        for ch in 'abcdefghijklmnopqrstuvwxyz':
            b = Button(text=ch.upper(), font_size='17sp', bold=True,
                       background_normal='', background_color=PANEL, color=TEXT)
            b.disabled = ch in self.used or self.finished
            b.bind(on_release=lambda btn, letter=ch: self.guess(letter))
            self.keyboard.add_widget(b)

    def guess(self, ch):
        if self.finished or ch in self.used:
            return
        self.used.add(ch)
        if ch in self.answer:
            self.revealed.add(ch)
        else:
            self.wrong += 1
        self.check_end()
        self.refresh()
        self.make_keyboard()

    def give_hint(self):
        if self.finished:
            return
        remaining = sorted(set(self.answer) - self.revealed)
        if not remaining:
            self.status.text = 'There are no hidden letters left to reveal.'
            return
        self.wrong += 1
        letter = random.choice(remaining)
        self.revealed.add(letter)
        self.used.add(letter)
        self.check_end()
        self.refresh()
        self.make_keyboard()

    def check_end(self):
        if set(self.answer).issubset(self.revealed):
            self.finished = True
            self.status.text = 'YOU WIN! Great guessing.'
        elif self.wrong >= MAX_WRONG:
            self.finished = True
            self.status.text = 'GAME OVER — the word was: ' + self.answer.upper()

    def refresh(self):
        stages = [
            '  +---+\n      |\n      |\n      |\n    _|_',
            '  +---+\n  |   |\n      |\n      |\n    _|_',
            '  +---+\n  |   |\n  O   |\n      |\n    _|_',
            '  +---+\n  |   |\n  O   |\n  |   |\n    _|_',
            '  +---+\n  |   |\n  O   |\n /|   |\n    _|_',
            '  +---+\n  |   |\n  O   |\n /|\\  |\n    _|_',
            '  +---+\n  |   |\n  O   |\n /|\\  |\n /    |\n    _|_',
            '  +---+\n  |   |\n  O   |\n /|\\  |\n / \\  |\n    _|_',
        ]
        stage = min(self.wrong, len(stages)-1)
        self.drawing.text = stages[stage]
        self.word_label.text = ' '.join(c.upper() if c in self.revealed else '_' for c in self.answer)
        self.used_label.text = 'Letters used: ' + (', '.join(sorted(self.used)).upper() if self.used else '—')
        if not self.finished:
            self.status.text = f'Wrong attempts: {self.wrong} / {MAX_WRONG}'
        self.hint_btn.disabled = self.finished or not (set(self.answer) - self.revealed)

    def on_stop(self):
        pass

if __name__ == '__main__':
    HangmanGame().run()
