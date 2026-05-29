import kivy
import kivy.app
import kivy.uix.widget
import kivy.uix.label
import kivy.uix.button
import kivy.uix.floatlayout
import kivy.uix.image
import kivy.uix.textinput
import kivy.graphics
import kivy.clock
import kivy.core.window
import kivy.core.audio
import kivy.properties
import kivy.animation   
import kivy.utils
from kivy.utils import platform
import random
import math
import os
import time
import json
import hashlib


# Keep a fixed window only while testing on desktop. iOS uses the device screen size.
if platform not in ('ios', 'android'):
    kivy.core.window.Window.size = (900, 700)
kivy.core.window.Window.clearcolor = kivy.utils.get_color_from_hex('#0a0a1a')  # Dark blue-black background


class InstructionScreen(kivy.uix.widget.Widget):
    """Instruction screen with game rules and controls"""

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.size = kivy.core.window.Window.size
        self._panel_bg = None
        self._panel_border = None
        self._title = None
        self._labels = []
        self.create_instructions()
        kivy.core.window.Window.bind(size=self._relayout)
        self._relayout()

    def create_instructions(self):
        self._title = kivy.uix.label.Label(
            text='[b][size=60]GEOMETRIC DASH[/size][/b]',
            markup=True,
            font_size=50,
            color=(1, 0.8, 0, 1),
            halign='center',
            valign='middle'
        )
        self.add_widget(self._title)


        with self.canvas:
            # subtle shadow
            kivy.graphics.Color(0, 0, 0, 0.35)
            kivy.graphics.Rectangle(pos=(0, 0), size=(0, 0))  # placeholder; updated in _relayout

            kivy.graphics.Color(0.08, 0.09, 0.18, 0.92)
            self._panel_bg = kivy.graphics.Rectangle(pos=(0, 0), size=(0, 0))
            kivy.graphics.Color(1, 0.8, 0, 0.55)
            self._panel_border = kivy.graphics.Line(rectangle=(0, 0, 0, 0), width=2)


        self._labels.append(kivy.uix.label.Label(
            text='[b]• OBJECTIVE[/b]',
            markup=True,
            font_size=24,
            color=(1, 0.8, 0, 1),
            halign='center',
            valign='middle'
        ))
        self.add_widget(self._labels[-1])

        self._labels.append(kivy.uix.label.Label(
            text='Run, jump, and survive as long as possible!\nAvoid obstacles and collect power-ups to achieve the highest score.',
            font_size=16,
            color=(1, 1, 1, 1),
            halign='center',
            valign='middle'
        ))
        self.add_widget(self._labels[-1])

        # Controls
        self._labels.append(kivy.uix.label.Label(
            text='[b]• CONTROLS[/b]',
            markup=True,
            font_size=24,
            color=(0, 1, 0, 1),
            halign='center',
            valign='middle'
        ))
        self.add_widget(self._labels[-1])

        self._labels.append(kivy.uix.label.Label(
            text='[color=00ff00]TAP[/color] - Jump / Start\n[color=ff0000]TAP AFTER GAME OVER[/color] - Restart\n[color=ffff00]Keyboard supported on desktop[/color]',
            markup=True,
            font_size=18,
            color=(1, 1, 1, 1),
            halign='center',
            valign='middle'
        ))
        self.add_widget(self._labels[-1])


        self._labels.append(kivy.uix.label.Label(
            text='[b]• OBSTACLES[/b]',
            markup=True,
            font_size=24,
            color=(1, 0, 0, 1),
            halign='center',
            valign='middle'
        ))
        self.add_widget(self._labels[-1])

        self._labels.append(kivy.uix.label.Label(
            text='[color=ff0000]• Spikes[/color] - Basic hazard\n[color=ff6600]• Saws[/color] - Rotating blades\n[color=ff0000]• Lasers[/color] - Flickering beams',
            markup=True,
            font_size=18,
            color=(1, 1, 1, 1),
            halign='center',
            valign='middle'
        ))
        self.add_widget(self._labels[-1])


        self._labels.append(kivy.uix.label.Label(
            text='[b]• POWER-UPS[/b]',
            markup=True,
            font_size=24,
            color=(0, 1, 0, 1),
            halign='center',
            valign='middle'
        ))
        self.add_widget(self._labels[-1])

        self._labels.append(kivy.uix.label.Label(
            text='[color=00ff00]• Speed Boost[/color] - Move faster (Green)\n'
                 '[color=ffffff]• Invincibility[/color] - Destroy obstacles (White)\n'
                 '[color=0000ff]• Slow Motion[/color] - Slower game speed (Blue)',
            markup=True,
            font_size=18,
            color=(1, 1, 1, 1),
            halign='center',
            valign='middle'
        ))
        self.add_widget(self._labels[-1])


        self._labels.append(kivy.uix.label.Label(
            text='[b][size=30]TAP [color=00ff00]ANYWHERE[/color] TO START![/size][/b]',
            markup=True,
            font_size=30,
            color=(1, 1, 1, 1),
            halign='center',
            valign='middle'
        ))
        self.add_widget(self._labels[-1])

    def _relayout(self, *args):
        w, h = kivy.core.window.Window.size
        cx, cy = w / 2, h / 2

        # Slightly larger panel so all guide text stays inside the box
        panel_w = min(820, w * 0.9)
        panel_h = min(520, h * 0.7)
        panel_x = cx - panel_w / 2
        panel_y = cy - panel_h / 2 - 20

        if self._panel_bg:
            self._panel_bg.pos = (panel_x, panel_y)
            self._panel_bg.size = (panel_w, panel_h)
        if self._panel_border:
            self._panel_border.rectangle = (panel_x, panel_y, panel_w, panel_h)

        if self._title:
            self._title.center = (cx, min(h - 70, panel_y + panel_h + 90))
            self._title.text_size = (w * 0.95, None)

        if not self._labels:
            return
        x = cx
        top = panel_y + panel_h - 40
        # Slightly tighter vertical spacing so all lines fit in the panel
        step = panel_h / 9.5
        sizes = [24, 16, 24, 18, 24, 18, 24, 18, 30]
        for i, lbl in enumerate(self._labels):
            lbl.center = (x, top - i * step)
            lbl.text_size = (panel_w * 0.92, None)
            if i < len(sizes):
                lbl.font_size = sizes[i]


class AuthScreen(kivy.uix.floatlayout.FloatLayout):
    """Login / signup overlay shown before gameplay starts."""

    def __init__(self, submit_callback, **kwargs):
        super().__init__(**kwargs)
        self.size_hint = (1, 1)
        self.mode = 'login'  # login | signup
        self.submit_callback = submit_callback

        with self.canvas:
            kivy.graphics.Color(0, 0, 0, 0.7)
            self._bg = kivy.graphics.Rectangle(pos=self.pos, size=self.size)
            kivy.graphics.Color(0.08, 0.09, 0.18, 0.95)
            self._panel = kivy.graphics.Rectangle(pos=(0, 0), size=(0, 0))
            kivy.graphics.Color(0.9, 0.75, 0.15, 0.8)
            self._panel_border = kivy.graphics.Line(rectangle=(0, 0, 0, 0), width=2)

        self.title = kivy.uix.label.Label(
            text='[b][size=40]ACCOUNT ACCESS[/size][/b]',
            markup=True,
            color=(1, 0.85, 0.2, 1),
            size_hint=(None, None)
        )
        self.subtitle = kivy.uix.label.Label(
            text='Log in to start the game',
            color=(1, 1, 1, 1),
            font_size=18,
            size_hint=(None, None)
        )

        self.username_input = kivy.uix.textinput.TextInput(
            hint_text='Username',
            multiline=False,
            size_hint=(None, None),
            size=(320, 44)
        )
        self.password_input = kivy.uix.textinput.TextInput(
            hint_text='Password',
            multiline=False,
            password=True,
            size_hint=(None, None),
            size=(320, 44)
        )
        self.confirm_input = kivy.uix.textinput.TextInput(
            hint_text='Confirm Password (signup only)',
            multiline=False,
            password=True,
            size_hint=(None, None),
            size=(320, 44),
            opacity=0,
            disabled=True
        )

        self.submit_btn = kivy.uix.button.Button(
            text='Log In',
            size_hint=(None, None),
            size=(150, 44),
            background_color=(0.1, 0.7, 0.2, 1)
        )
        self.toggle_btn = kivy.uix.button.Button(
            text='Create Account',
            size_hint=(None, None),
            size=(150, 44),
            background_color=(0.2, 0.45, 0.85, 1)
        )
        self.message = kivy.uix.label.Label(
            text='',
            color=(1, 0.6, 0.6, 1),
            font_size=16,
            size_hint=(None, None)
        )

        self.submit_btn.bind(on_press=self._submit)
        self.toggle_btn.bind(on_press=self._toggle_mode)

        self.add_widget(self.title)
        self.add_widget(self.subtitle)
        self.add_widget(self.username_input)
        self.add_widget(self.password_input)
        self.add_widget(self.confirm_input)
        self.add_widget(self.submit_btn)
        self.add_widget(self.toggle_btn)
        self.add_widget(self.message)

        self.bind(pos=self._relayout, size=self._relayout)
        kivy.core.window.Window.bind(size=self._relayout)
        self._relayout()

    def _toggle_mode(self, *args):
        self.mode = 'signup' if self.mode == 'login' else 'login'
        is_signup = self.mode == 'signup'
        self.submit_btn.text = 'Create Account' if is_signup else 'Log In'
        self.toggle_btn.text = 'Back to Log In' if is_signup else 'Create Account'
        self.subtitle.text = 'Create your account' if is_signup else 'Log in to start the game'
        self.confirm_input.disabled = not is_signup
        self.confirm_input.opacity = 1 if is_signup else 0
        if not is_signup:
            self.confirm_input.text = ''
        self.message.text = ''
        self._relayout()

    def _submit(self, *args):
        username = self.username_input.text.strip()
        password = self.password_input.text
        confirm = self.confirm_input.text

        if not username or not password:
            self.message.text = 'Username and password are required.'
            return
        if self.mode == 'signup' and password != confirm:
            self.message.text = 'Passwords do not match.'
            return

        ok, msg = self.submit_callback(self.mode, username, password)
        self.message.text = msg
        self.message.color = (0.55, 1, 0.55, 1) if ok else (1, 0.6, 0.6, 1)

        if ok:
            self.password_input.text = ''
            self.confirm_input.text = ''

    def _relayout(self, *args):
        w, h = kivy.core.window.Window.size
        panel_w = min(460, w * 0.9)
        panel_h = 370
        panel_x = (w - panel_w) / 2
        panel_y = (h - panel_h) / 2
        self._bg.pos = (0, 0)
        self._bg.size = (w, h)
        self._panel.pos = (panel_x, panel_y)
        self._panel.size = (panel_w, panel_h)
        self._panel_border.rectangle = (panel_x, panel_y, panel_w, panel_h)

        cx = w / 2
        self.title.center = (cx, panel_y + panel_h - 45)
        self.subtitle.center = (cx, panel_y + panel_h - 90)

        self.username_input.center = (cx, panel_y + panel_h - 145)
        self.password_input.center = (cx, panel_y + panel_h - 200)
        self.confirm_input.center = (cx, panel_y + panel_h - 255)

        btn_y = panel_y + 66
        self.submit_btn.center = (cx - 85, btn_y)
        self.toggle_btn.center = (cx + 85, btn_y)
        self.message.center = (cx, panel_y + 24)


class DifficultyMenuScreen(kivy.uix.floatlayout.FloatLayout):
    """Difficulty selection shown after successful auth."""

    def __init__(self, select_callback, **kwargs):
        super().__init__(**kwargs)
        self.size_hint = (1, 1)
        self.select_callback = select_callback

        with self.canvas:
            kivy.graphics.Color(0, 0, 0, 0.7)
            self._bg = kivy.graphics.Rectangle(pos=self.pos, size=self.size)
            kivy.graphics.Color(0.08, 0.09, 0.18, 0.95)
            self._panel = kivy.graphics.Rectangle(pos=(0, 0), size=(0, 0))
            kivy.graphics.Color(0.9, 0.75, 0.15, 0.8)
            self._panel_border = kivy.graphics.Line(rectangle=(0, 0, 0, 0), width=2)

        self.title = kivy.uix.label.Label(
            text='[b][size=40]SELECT DIFFICULTY[/size][/b]',
            markup=True,
            color=(1, 0.85, 0.2, 1),
            size_hint=(None, None)
        )
        self.subtitle = kivy.uix.label.Label(
            text='Choose your mode before starting',
            color=(1, 1, 1, 1),
            font_size=18,
            size_hint=(None, None)
        )

        self.easy_btn = kivy.uix.button.Button(
            text='EASY\nForgiving speed and simpler patterns',
            size_hint=(None, None),
            size=(240, 90),
            halign='center',
            valign='middle',
            background_color=(0.15, 0.7, 0.25, 1)
        )
        self.medium_btn = kivy.uix.button.Button(
            text='MEDIUM\nMore pressure + a new obstacle',
            size_hint=(None, None),
            size=(240, 90),
            halign='center',
            valign='middle',
            background_color=(0.85, 0.55, 0.15, 1)
        )
        self.hard_btn = kivy.uix.button.Button(
            text='HARD\nAggressive pace + extra hazards',
            size_hint=(None, None),
            size=(240, 90),
            halign='center',
            valign='middle',
            background_color=(0.75, 0.2, 0.2, 1)
        )

        self.easy_btn.bind(on_press=lambda *_: self.select_callback('easy'))
        self.medium_btn.bind(on_press=lambda *_: self.select_callback('medium'))
        self.hard_btn.bind(on_press=lambda *_: self.select_callback('hard'))

        self.add_widget(self.title)
        self.add_widget(self.subtitle)
        self.add_widget(self.easy_btn)
        self.add_widget(self.medium_btn)
        self.add_widget(self.hard_btn)

        self.bind(pos=self._relayout, size=self._relayout)
        kivy.core.window.Window.bind(size=self._relayout)
        self._relayout()

    def _relayout(self, *args):
        w, h = kivy.core.window.Window.size
        panel_w = min(820, w * 0.92)
        panel_h = 360
        panel_x = (w - panel_w) / 2
        panel_y = (h - panel_h) / 2
        self._bg.pos = (0, 0)
        self._bg.size = (w, h)
        self._panel.pos = (panel_x, panel_y)
        self._panel.size = (panel_w, panel_h)
        self._panel_border.rectangle = (panel_x, panel_y, panel_w, panel_h)

        cx = w / 2
        self.title.center = (cx, panel_y + panel_h - 50)
        self.subtitle.center = (cx, panel_y + panel_h - 95)

        spacing = panel_w / 3
        y = panel_y + panel_h / 2 - 35
        self.easy_btn.center = (panel_x + spacing * 0.55, y)
        self.medium_btn.center = (panel_x + spacing * 1.5, y)
        self.hard_btn.center = (panel_x + spacing * 2.45, y)


class Particle(kivy.uix.widget.Widget):

    velocity_x = kivy.properties.NumericProperty(0)
    velocity_y = kivy.properties.NumericProperty(0)
    lifetime = kivy.properties.NumericProperty(1.0)
    age = kivy.properties.NumericProperty(0)

    def __init__(self, pos, color, size=5, **kwargs):
        super().__init__(**kwargs)
        self.pos = pos
        self.color = color
        self.size = (size, size)
        self.velocity_x = random.uniform(-3, 3)
        self.velocity_y = random.uniform(2, 8)
        self.lifetime = random.uniform(0.5, 1.5)
        self.age = 0
        self.update_canvas()

    def update_canvas(self, *args):
        self.canvas.clear()
        alpha = max(0, 1 - (self.age / self.lifetime))
        with self.canvas:
            kivy.graphics.Color(self.color[0], self.color[1], self.color[2], alpha)
            kivy.graphics.Ellipse(pos=self.pos, size=self.size)

    def update(self, dt):
        self.age += dt
        self.x += self.velocity_x
        self.y += self.velocity_y
        self.velocity_y -= 0.3  # Gravity for particles
        self.update_canvas()
        return self.age >= self.lifetime


class ParticleSystem(kivy.uix.widget.Widget):


    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.particles = []

    def emit(self, pos, color, count=10):
        for _ in range(count):
            particle = Particle(pos, color)
            self.particles.append(particle)
            self.add_widget(particle)

    def update(self, dt):
        for particle in self.particles[:]:
            if particle.update(dt):
                self.particles.remove(particle)
                self.remove_widget(particle)


class TrailSegment(kivy.uix.widget.Widget):


    def __init__(self, pos, color, **kwargs):
        super().__init__(**kwargs)
        self.pos = pos
        self.color = color
        self.lifetime = 0.3
        self.age = 0
        self.size = (15, 15)
        self.update_canvas()

    def update_canvas(self, *args):
        self.canvas.clear()
        alpha = max(0, 1 - (self.age / self.lifetime))
        with self.canvas:
            kivy.graphics.Color(self.color[0], self.color[1], self.color[2], alpha * 0.5)
            kivy.graphics.Rectangle(pos=self.pos, size=self.size)

    def update(self, dt):
        self.age += dt
        self.update_canvas()
        return self.age >= self.lifetime


class EnhancedPlayer(kivy.uix.widget.Widget):
    velocity_y = kivy.properties.NumericProperty(0)
    gravity = kivy.properties.NumericProperty(-0.65)  # Balanced gravity
    jump_strength = kivy.properties.NumericProperty(15)  # Good jump height
    is_on_ground = kivy.properties.BooleanProperty(True)
    is_jumping = kivy.properties.BooleanProperty(False)


    color = kivy.properties.ListProperty([1, 0.8, 0])  # Gold
    is_invincible = kivy.properties.BooleanProperty(False)
    is_slowed = kivy.properties.BooleanProperty(False)
    is_speed_boosted = kivy.properties.BooleanProperty(False)
    trail_enabled = kivy.properties.BooleanProperty(True)
    rotation = kivy.properties.NumericProperty(0)
    pulse_size = kivy.properties.NumericProperty(1.0)

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.size = (35, 35)
        self.pos = (150, 250)
        self.trail = []
        self.ground_y = 250
        self.bind(pos=self.update_canvas, size=self.update_canvas)
        self.update_canvas()

        # Pulse animation
        self.pulse_animation = kivy.animation.Animation(pulse_size=1.2, duration=0.5) + kivy.animation.Animation(pulse_size=1.0, duration=0.5)
        self.pulse_animation.repeat = True
        self.pulse_animation.start(self)

    def update_canvas(self, *args):
        self.canvas.clear()

        with self.canvas:

            pulse_factor = self.pulse_size if not self.is_invincible else 1.5
            kivy.graphics.Color(self.color[0], self.color[1], self.color[2], 0.3 * pulse_factor)
            kivy.graphics.Ellipse(pos=(self.x - 5 * pulse_factor, self.y - 5 * pulse_factor),
                                  size=(self.width + 10 * pulse_factor, self.height + 10 * pulse_factor))


            kivy.graphics.Color(*self.color)

            if self.is_invincible:
                points = []
                cx, cy = self.center_x, self.center_y
                for i in range(5):
                    angle = i * 72 - 90
                    x1 = cx + 20 * math.cos(math.radians(angle))
                    y1 = cy + 20 * math.sin(math.radians(angle))
                    angle += 36
                    x2 = cx + 10 * math.cos(math.radians(angle))
                    y2 = cy + 10 * math.sin(math.radians(angle))
                    points.extend([x1, y1, x2, y2])
                kivy.graphics.Line(points=points + points[:2], width=2)  # close the star path
            else:

                kivy.graphics.Rectangle(pos=self.pos, size=self.size)


                kivy.graphics.Color(1, 1, 1, 0.2)
                kivy.graphics.Line(rectangle=(self.x + 2, self.y + 2, self.width - 4, self.height - 4), width=1)

    def add_trail(self):
        if self.trail_enabled and not self.is_on_ground:
            trail = TrailSegment((self.x - 20, self.y), self.color)
            self.trail.append(trail)
            return trail
        return None

    def update_trail(self, dt):
        for trail in self.trail[:]:
            if trail.update(dt):
                self.trail.remove(trail)

    def update(self, dt):
        # Convert "per-frame" tuning into "per-second" behavior.
        # The original code assumed ~60 FPS, so we scale by dt*60.
        frame_dt = dt * 60.0

        # Apply gravity
        self.velocity_y += self.gravity * frame_dt
        self.y += self.velocity_y * frame_dt

        # Ground collision detection
        if self.y <= self.ground_y:
            self.y = self.ground_y
            self.velocity_y = 0
            self.is_on_ground = True
            self.is_jumping = False
            return "landed"
        else:
            self.is_on_ground = False


        self.rotation = self.velocity_y * 2

        self.update_canvas()
        return None

    def jump(self):
        """Simple jump that works every time on ground"""
        if self.is_on_ground and not self.is_jumping:
            self.velocity_y = self.jump_strength
            self.is_jumping = True
            self.is_on_ground = False
            return True
        return False


class SpikeObstacle(kivy.uix.widget.Widget):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.size = (25, 50)
        self.pos = (1200, 230)
        self.speed = 6
        self.rotation = 0
        self.bind(pos=self.update_canvas)
        self.update_canvas()

    def update_canvas(self, *args):
        self.canvas.clear()


        with self.canvas:
            kivy.graphics.Color(1, 0, 0, 0.3)
            kivy.graphics.Ellipse(pos=(self.x - 5, self.y - 5), size=(self.width + 10, self.height + 10))


            kivy.graphics.Color(1, 0.2, 0.2)
            points = [
                self.x, self.y,
                self.x + self.width, self.y,
                self.x + self.width / 2, self.y + self.height
            ]
            kivy.graphics.Triangle(points=points)


            kivy.graphics.Color(1, 1, 1, 0.3)
            kivy.graphics.Line(points=points, width=1)

    def update(self, dt):
        frame_dt = dt * 60.0
        self.x -= self.speed * frame_dt
        self.rotation += 2 * frame_dt
        self.update_canvas()

    def is_offscreen(self):
        return self.x + self.width < 0


class SawObstacle(kivy.uix.widget.Widget):


    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.size = (40, 40)
        self.pos = (1200, 240)
        self.speed = 5
        self.rotation = 0
        self.bind(pos=self.update_canvas)
        self.update_canvas()

    def update_canvas(self, *args):
        self.canvas.clear()

        with self.canvas:
            # Glow
            kivy.graphics.Color(1, 0.5, 0, 0.3)
            kivy.graphics.Ellipse(pos=(self.x - 5, self.y - 5), size=(self.width + 10, self.height + 10))

            # Main body
            kivy.graphics.Color(0.8, 0.4, 0)
            kivy.graphics.Ellipse(pos=self.pos, size=self.size)

            # Teeth
            kivy.graphics.Color(1, 0.8, 0)
            cx, cy = self.center_x, self.center_y
            for i in range(8):
                angle = math.radians(self.rotation + i * 45)
                x1 = cx + 15 * math.cos(angle)
                y1 = cy + 15 * math.sin(angle)
                x2 = cx + 25 * math.cos(angle)
                y2 = cy + 25 * math.sin(angle)
                kivy.graphics.Line(points=[x1, y1, x2, y2], width=2)

    def update(self, dt):
        frame_dt = dt * 60.0
        self.x -= self.speed * frame_dt
        self.rotation += 5 * frame_dt
        self.update_canvas()

    def is_offscreen(self):
        return self.x + self.width < 0


class LaserObstacle(kivy.uix.widget.Widget):
    

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.size = (15, 100)
        self.pos = (1200, 200)
        self.speed = 4
        self.active = True
        self.flicker_timer = 0
        self.flicker_period = 0.5  # seconds; was ~30 frames at 60 FPS
        self.bind(pos=self.update_canvas)
        self.update_canvas()

    def update_canvas(self, *args):
        self.canvas.clear()

        with self.canvas:
            if self.active:
                # Laser beam
                kivy.graphics.Color(1, 0, 0, 0.8)
                kivy.graphics.Line(points=[self.x + 7, self.y, self.x + 7, self.y + 100], width=5)

                # Glow
                kivy.graphics.Color(1, 0, 0, 0.2)
                kivy.graphics.Line(points=[self.x + 7, self.y, self.x + 7, self.y + 100], width=15)

                # Emitter
                kivy.graphics.Color(1, 0.2, 0.2)
                kivy.graphics.Rectangle(pos=(self.x, self.y - 10), size=(15, 15))

    def update(self, dt):
        frame_dt = dt * 60.0
        self.x -= self.speed * frame_dt
        # Flicker effect
        self.flicker_timer += dt
        if self.flicker_timer > self.flicker_period:
            self.flicker_timer = 0.0
            self.active = not self.active
        self.update_canvas()

    def is_offscreen(self):
        return self.x + self.width < 0


class HopperObstacle(kivy.uix.widget.Widget):
    """Medium+ obstacle that hops up/down while moving left."""

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.size = (30, 45)
        self.pos = (1200, 250)
        self.base_y = 250
        self.speed = 5
        self.phase = random.uniform(0, math.pi * 2)
        self.bind(pos=self.update_canvas)
        self.update_canvas()

    def update_canvas(self, *args):
        self.canvas.clear()
        with self.canvas:
            kivy.graphics.Color(0.9, 0.2, 0.9, 0.25)
            kivy.graphics.Ellipse(pos=(self.x - 6, self.y - 6), size=(self.width + 12, self.height + 12))
            kivy.graphics.Color(0.9, 0.2, 0.9, 1)
            kivy.graphics.Rectangle(pos=self.pos, size=self.size)
            kivy.graphics.Color(1, 1, 1, 0.25)
            kivy.graphics.Line(rectangle=(self.x + 2, self.y + 2, self.width - 4, self.height - 4), width=1)

    def update(self, dt):
        frame_dt = dt * 60.0
        self.x -= self.speed * frame_dt
        self.phase += 0.12 * frame_dt
        self.y = self.base_y + math.sin(self.phase) * 32
        self.update_canvas()

    def is_offscreen(self):
        return self.x + self.width < 0


class MeteorObstacle(kivy.uix.widget.Widget):
    """Hard-only obstacle that drops diagonally from above."""

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.size = (28, 28)
        self.pos = (1200, random.randint(430, 660))
        self.speed = 6
        self.fall_speed = random.uniform(3.5, 6.0)
        self.bind(pos=self.update_canvas)
        self.update_canvas()

    def update_canvas(self, *args):
        self.canvas.clear()
        with self.canvas:
            kivy.graphics.Color(1, 0.45, 0, 0.25)
            kivy.graphics.Ellipse(pos=(self.x - 10, self.y - 10), size=(self.width + 20, self.height + 20))
            kivy.graphics.Color(1, 0.45, 0, 1)
            kivy.graphics.Ellipse(pos=self.pos, size=self.size)

    def update(self, dt):
        frame_dt = dt * 60.0
        self.x -= self.speed * frame_dt
        self.y -= self.fall_speed * frame_dt
        self.update_canvas()

    def is_offscreen(self):
        return self.x + self.width < 0 or self.y + self.height < 220


class PowerUp(kivy.uix.widget.Widget):
    def __init__(self, power_type="speed", **kwargs):
        super().__init__(**kwargs)
        self.size = (30, 30)
        # Keep power-ups within a reachable band so they feel "collectible"
        # without requiring near-maximum jump height.
        self.pos = (1200, random.randint(260, 320))
        self.speed = 4
        self.power_type = power_type
        self.float_offset = 0
        self.bind(pos=self.update_canvas)
        self.update_canvas()

    def update_canvas(self, *args):
        self.canvas.clear()

        with self.canvas:
            # Glow
            if self.power_type == "speed":
                kivy.graphics.Color(0, 1, 0, 0.4)
                power_color = [0, 1, 0]
            elif self.power_type == "invincibility":
                kivy.graphics.Color(1, 1, 1, 0.4)
                power_color = [1, 1, 1]
            else:  # slowmo
                kivy.graphics.Color(0, 0, 1, 0.4)
                power_color = [0, 0, 1]

            kivy.graphics.Ellipse(pos=(self.x - 5, self.y - 5), size=(self.width + 10, self.height + 10))

            # Main power-up
            kivy.graphics.Color(*power_color)
            kivy.graphics.Ellipse(pos=self.pos, size=self.size)

            # Icon
            kivy.graphics.Color(1, 1, 1)
            if self.power_type == "speed":
                # Lightning bolt
                points = [
                    self.x + 15, self.y + 8,
                    self.x + 10, self.y + 18,
                    self.x + 20, self.y + 18,
                    self.x + 15, self.y + 28
                ]
                kivy.graphics.Line(points=points, width=2)
            elif self.power_type == "invincibility":
                # Star
                kivy.graphics.Line(circle=(self.center_x, self.center_y, 7), width=2)
            else:  # slowmo
                # Clock
                kivy.graphics.Line(circle=(self.center_x, self.center_y, 7), width=2)
                kivy.graphics.Line(points=[self.center_x, self.center_y, self.center_x + 4, self.center_y + 4], width=2)

    def update(self, dt):
        frame_dt = dt * 60.0
        self.x -= self.speed * frame_dt
        # Floating animation
        self.float_offset += 0.1 * frame_dt
        self.y += math.sin(self.float_offset) * 1 * frame_dt
        self.update_canvas()

    def is_offscreen(self):
        return self.x + self.width < 0


class Background(kivy.uix.widget.Widget):
    """Animated background with stars"""

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.stars = []
        self.clouds = []

        # Create stars
        for _ in range(80):
            self.stars.append({
                'pos': (random.randint(0, 1200), random.randint(0, 700)),
                'size': random.randint(1, 4),
                'speed': random.uniform(0.2, 1),
                'phase': random.uniform(0, 2 * math.pi)
            })

        # Create clouds
        for _ in range(5):
            self.clouds.append({
                'pos': (random.randint(0, 1200), random.randint(400, 650)),
                'size': random.randint(50, 100),
                'speed': random.uniform(0.5, 1.5)
            })

        self.update_canvas()

    def update_canvas(self, *args):
        self.canvas.clear()

        # Draw stars
        with self.canvas:
            for star in self.stars:
                # Twinkling effect
                brightness = 0.5 + 0.5 * math.sin(star['phase'] + kivy.clock.Clock.get_boottime() * 3)
                kivy.graphics.Color(brightness, brightness, brightness)
                kivy.graphics.Ellipse(pos=star['pos'], size=(star['size'], star['size']))

        # Draw clouds
        with self.canvas:
            for cloud in self.clouds:
                kivy.graphics.Color(0.3, 0.3, 0.4, 0.2)
                kivy.graphics.Ellipse(pos=cloud['pos'], size=(cloud['size'], cloud['size'] / 2))

    def update(self, dt):
        # Move stars
        for star in self.stars:
            star['pos'] = (star['pos'][0] - star['speed'], star['pos'][1])
            if star['pos'][0] < -10:
                star['pos'] = (1210, random.randint(0, 700))

        # Move clouds
        for cloud in self.clouds:
            cloud['pos'] = (cloud['pos'][0] - cloud['speed'], cloud['pos'][1])
            if cloud['pos'][0] < -100:
                cloud['pos'] = (1300, random.randint(400, 650))

        self.update_canvas()


class Ground(kivy.uix.widget.Widget):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.size = (1200, 40)
        self.pos = (0, 250)
        self.bind(pos=self.update_canvas)
        self.update_canvas()

    def update_canvas(self, *args):
        self.canvas.clear()
        with self.canvas:
            # Ground base with gradient
            kivy.graphics.Color(0.2, 0.2, 0.2)
            kivy.graphics.Rectangle(pos=self.pos, size=self.size)

            # Ground pattern (tiles)
            kivy.graphics.Color(0.3, 0.3, 0.3)
            for i in range(24):
                x = self.x + i * 50
                kivy.graphics.Rectangle(pos=(x, self.y), size=(45, 5))

            # Top highlight
            kivy.graphics.Color(0.5, 0.5, 0.5, 0.5)
            kivy.graphics.Line(points=[self.x, self.y + self.height, self.x + self.width, self.y + self.height], width=2)


class UIManager(kivy.uix.widget.Widget):
    """Manages all UI elements"""

    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        # Score display – labels only (no surrounding box)
        self.hud_pos = (20, 560)
        self.hud_size = (0, 0)

        self.score_label = kivy.uix.label.Label(
            text='Score: 0',
            font_size=34,
            pos=(self.hud_pos[0], self.hud_pos[1] + 40),
            color=(1, 1, 1, 1),
            bold=True,
            size_hint=(None, None)
        )

        self.high_score_label = kivy.uix.label.Label(
            text='Best: 0',
            font_size=22,
            pos=(self.hud_pos[0] + 20, self.hud_pos[1]),
            color=(1, 0.8, 0, 1),
            size_hint=(None, None)
        )

        # Power-up text is a bit smaller and can wrap to stay inside box
        self.power_up_label = kivy.uix.label.Label(
            text='',
            font_size=18,
            pos=(self.hud_pos[0] + 20, self.hud_pos[1] + 10),
            color=(0, 1, 0, 1),
            size_hint=(None, None),
            halign='left',
            valign='bottom'
        )

        self.instruction_hint = kivy.uix.label.Label(
            text='H = Help | Space/Click = Jump',
            font_size=16,
            pos=(850, 20),
            color=(0.5, 0.5, 0.5, 1),
            size_hint=(None, None)
        )

        self.music_status = kivy.uix.label.Label(
            text='Music: (loading)',
            font_size=14,
            pos=(20, 20),
            color=(0.5, 0.5, 0.5, 1),
            size_hint=(None, None)
        )

        self.add_widget(self.score_label)
        self.add_widget(self.high_score_label)
        self.add_widget(self.power_up_label)
        self.add_widget(self.instruction_hint)
        self.add_widget(self.music_status)

        self.bind(pos=self._update_hud_canvas, size=self._update_hud_canvas)
        kivy.core.window.Window.bind(size=self._update_hud_layout)
        self._update_hud_layout()

    def _update_hud_layout(self, *args):
        w, h = kivy.core.window.Window.size
        # Score text is always at a fixed offset from the top-left corner
        self.score_label.pos = (20, h - 60)
        self.high_score_label.pos = (20, h - 100)
        self.power_up_label.pos = (20, h - 130)
        self.music_status.pos = (20, 20)

        # Bottom-right hint
        hint_w = 260
        self.instruction_hint.pos = (max(20, w - hint_w - 20), 20)
        self._update_hud_canvas()

    def _update_hud_canvas(self, *args):
        # No HUD box to update; just keep labels in place
        return

    def update_score(self, score, high_score):
        self.score_label.text = f'Score: {score}'
        self.high_score_label.text = f'Best: {high_score}'

    def show_power_up(self, power_type, duration):
        power_names = {
            'speed': '⚡ SPEED BOOST',
            'invincibility': '✨ INVINCIBILITY',
            'slowmo': '⏱️ SLOW MOTION'
        }
        colors = {
            'speed': (0, 1, 0, 1),
            'invincibility': (1, 1, 1, 1),
            'slowmo': (0, 0, 1, 1)
        }
        self.power_up_label.text = f'{power_names[power_type]}: {duration:.1f}s'
        self.power_up_label.color = colors[power_type]

        # Flash animation
        anim = kivy.animation.Animation(color=(1, 1, 1, 1), duration=0.1) + kivy.animation.Animation(color=colors[power_type], duration=0.1)
        anim.repeat = True
        anim.start(self.power_up_label)

    def hide_power_up(self):
        self.power_up_label.text = ''
        kivy.animation.Animation.cancel_all(self.power_up_label)

    def set_music_status(self, text, ok=True):
        self.music_status.text = text
        self.music_status.color = (0.6, 1.0, 0.6, 1) if ok else (1.0, 0.6, 0.6, 1)


class EnhancedGeometricDashGame(kivy.uix.widget.Widget):
    score = kivy.properties.NumericProperty(0)
    high_score = kivy.properties.NumericProperty(0)
    game_over = False
    game_speed = kivy.properties.NumericProperty(6)
    # Difficulty ramp changes `game_speed`. Power-ups adjust `speed_multiplier`.
    speed_multiplier = kivy.properties.NumericProperty(1.0)
    base_game_speed = kivy.properties.NumericProperty(6.0)
    power_up_active = False
    power_up_timer = 0
    power_up_type = ''
    show_instructions = kivy.properties.BooleanProperty(True)

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self._base_dir = os.path.dirname(os.path.abspath(__file__))
        self._data_dir = self._app_data_dir()

        # Background music (optional). We prefer explicit names first,
        # then fall back to the first audio file found in the project tree.
        self.background_music_candidates = ('background.ogg', 'background.wav', 'background.mp3')
        self.background_music_extensions = ('.ogg', '.wav', '.mp3')
        self.background_music_file = None
        self.background_music = None
        self.music_is_playing = False
        self.music_start_perf = None
        self.music_elapsed_offset = 0.0

        self.obstacles = []
        self.power_ups = []
        self.player = None
        self.particle_system = None
        self.background = None
        self.ground = None
        self.ui_manager = None
        self.instruction_screen = None
        self.auth_screen = None
        self.difficulty_screen = None
        self.current_user = None
        self.trail_timer = 0
        self.jump_cooldown = 0
        self.combo_multiplier = 1
        self.obstacles_passed = 0
        self.mode = 'easy'
        self.mode_config = {}

        # Gameplay tuning knobs
        self.time_elapsed = 0.0
        self.obstacle_spawn_timer = 0.0
        self.powerup_spawn_timer = 0.0
        self.last_obstacle_type = None
        self.consecutive_lasers = 0
        self.obstacle_spawn_timer = random.uniform(0.7, 1.5)
        self.powerup_spawn_timer = random.uniform(6.0, 10.0)
        self._set_mode('easy')

        # Gameplay keyboard is bound only after auth succeeds.
        self._keyboard = None

        # Load sounds
        self.load_sounds()

        # Initialize game
        self.init_game()

        # Start game loops
        kivy.clock.Clock.schedule_interval(self.update, 1.0 / 60.0)
        # Obstacle/power-up spawning uses timers inside `update(dt)` so
        # randomness is re-rolled correctly after each spawn.

    def load_sounds(self):
        """Load sound effects (silent if files missing)"""
        self.sounds = {}
        sound_files = {
            'jump': 'jump.wav',
            'collect': 'collect.wav',
            'hit': 'hit.wav',
            'powerup': 'powerup.wav',
            'combo': 'combo.wav'
        }

        for name, filename in sound_files.items():
            if os.path.exists(filename):
                self.sounds[name] = kivy.core.audio.SoundLoader.load(filename)
            else:
                self.sounds[name] = None

    def play_sound(self, name):
        """Play sound if available"""
        if self.sounds.get(name):
            self.sounds[name].play()

    def _app_data_dir(self):
        """Return a writable folder for iOS/Android/desktop user data."""
        app = kivy.app.App.get_running_app()
        data_dir = getattr(app, 'user_data_dir', None) if app else None
        if not data_dir:
            data_dir = self._base_dir
        try:
            os.makedirs(data_dir, exist_ok=True)
        except Exception:
            data_dir = self._base_dir
        return data_dir

    def _data_path(self, filename):
        return os.path.join(self._data_dir, filename)

    def _users_path(self):
        return self._data_path('users.json')

    def _highscore_path(self):
        return self._data_path('highscore.txt')

    def _bind_game_keyboard(self):
        if self._keyboard is not None:
            return
        self._keyboard = kivy.core.window.Window.request_keyboard(self._on_keyboard_closed, self)
        if self._keyboard:
            self._keyboard.bind(on_key_down=self._on_key_down)

    def _release_game_keyboard(self):
        if self._keyboard is None:
            return
        try:
            self._keyboard.unbind(on_key_down=self._on_key_down)
        except Exception:
            pass
        try:
            self._keyboard.release()
        except Exception:
            pass
        self._keyboard = None

    def _load_users(self):
        try:
            with open(self._users_path(), 'r', encoding='utf-8') as f:
                data = json.load(f)
            if isinstance(data, dict):
                return data
        except Exception:
            pass
        return {}

    def _save_users(self, users):
        try:
            with open(self._users_path(), 'w', encoding='utf-8') as f:
                json.dump(users, f, indent=2)
        except Exception:
            return False
        return True

    def _hash_password(self, username, password):
        seed = f'{username.lower()}::{password}'
        return hashlib.sha256(seed.encode('utf-8')).hexdigest()

    def show_auth_screen(self):
        if self.auth_screen:
            return
        self._release_game_keyboard()
        self.auth_screen = AuthScreen(self._handle_auth_submit)
        self.add_widget(self.auth_screen)

    def show_difficulty_screen(self):
        if self.difficulty_screen:
            return
        self._release_game_keyboard()
        self.difficulty_screen = DifficultyMenuScreen(self._on_mode_selected)
        self.add_widget(self.difficulty_screen)

    def _set_mode(self, mode):
        presets = {
            'easy': {
                'base_speed': 5.2,
                'ramp_speed': 3.0,
                'obstacle_delay_scale': 1.25,
                'powerup_delay_scale': 0.85,
                'allow_hopper': False,
                'allow_meteor': False,
                'extra_spawn_chance': 0.0,
                'laser_allowed': False,
                'jump_strength': 15.5
            },
            'medium': {
                'base_speed': 6.2,
                'ramp_speed': 4.3,
                'obstacle_delay_scale': 1.0,
                'powerup_delay_scale': 1.0,
                'allow_hopper': True,
                'allow_meteor': False,
                'extra_spawn_chance': 0.08,
                'laser_allowed': True,
                'jump_strength': 15.0
            },
            'hard': {
                'base_speed': 7.1,
                'ramp_speed': 5.6,
                'obstacle_delay_scale': 0.78,
                'powerup_delay_scale': 1.15,
                'allow_hopper': True,
                'allow_meteor': True,
                'extra_spawn_chance': 0.24,
                'laser_allowed': True,
                'jump_strength': 14.4
            }
        }
        self.mode = mode if mode in presets else 'easy'
        self.mode_config = presets[self.mode]
        self.base_game_speed = self.mode_config['base_speed']
        if self.player:
            self.player.jump_strength = self.mode_config['jump_strength']

    def _on_mode_selected(self, mode):
        self._set_mode(mode)
        if self.difficulty_screen:
            self.remove_widget(self.difficulty_screen)
            self.difficulty_screen = None
        self._bind_game_keyboard()
        self.show_instruction_screen()
        self.show_instructions = True

    def _handle_auth_submit(self, mode, username, password):
        users = self._load_users()
        key = username.strip().lower()

        if len(key) < 3:
            return False, 'Username must be at least 3 characters.'
        if len(password) < 4:
            return False, 'Password must be at least 4 characters.'

        if mode == 'signup':
            if key in users:
                return False, 'Username already exists. Please log in.'
            users[key] = self._hash_password(username, password)
            if not self._save_users(users):
                return False, 'Could not save account data.'
            self.current_user = username
            self._finish_auth_success()
            return True, 'Account created. Welcome!'

        # login mode
        if key not in users:
            return False, 'Account not found. Create one first.'
        if users.get(key) != self._hash_password(username, password):
            return False, 'Incorrect password.'

        self.current_user = username
        self._finish_auth_success()
        return True, 'Login successful!'

    def _finish_auth_success(self):
        if self.auth_screen:
            self.remove_widget(self.auth_screen)
            self.auth_screen = None
        self.show_difficulty_screen()

    def _music_path(self):
        if not self.background_music_file:
            return None
        return os.path.join(self._base_dir, self.background_music_file)

    def _find_music_file(self):
        # 1) Prefer explicit filenames in the project root.
        for candidate in self.background_music_candidates:
            path = os.path.join(self._base_dir, candidate)
            if os.path.exists(path):
                return candidate

        # 2) Fall back to first supported audio file anywhere in project.
        for root, _, files in os.walk(self._base_dir):
            for file_name in sorted(files):
                lower_name = file_name.lower()
                if lower_name.endswith(self.background_music_extensions):
                    full_path = os.path.join(root, file_name)
                    return os.path.relpath(full_path, self._base_dir)

        return None

    def _ensure_music_loaded(self):
        if self.background_music is not None:
            return

        picked = self._find_music_file()
        self.background_music_file = picked
        if not picked:
            self.background_music = None
            if self.ui_manager:
                self.ui_manager.set_music_status('Music: missing (.mp3/.ogg/.wav not found)', ok=False)
            return

        music_path = self._music_path()
        try:
            self.background_music = kivy.core.audio.SoundLoader.load(music_path)
        except Exception:
            self.background_music = None

        if not self.background_music:
            if self.ui_manager:
                self.ui_manager.set_music_status(f'Music: failed ({picked}) - try .ogg/.wav', ok=False)
        else:
            if self.ui_manager:
                self.ui_manager.set_music_status(f'Music: loaded ({picked})', ok=True)

    def start_background_music(self):
        self._ensure_music_loaded()
        if not self.background_music:
            return

        try:
            self.background_music.loop = True
        except Exception:
            pass

        try:
            # Ensure timeline sync by restarting playback.
            self.background_music.stop()
            try:
                self.background_music.volume = 1.0
            except Exception:
                pass
            self.background_music.play()
        except Exception:
            return

        self.music_is_playing = True
        self.music_start_perf = time.perf_counter()
        self.music_elapsed_offset = 0.0
        if self.ui_manager:
            self.ui_manager.set_music_status(f'Music: playing ({self.background_music_file})', ok=True)

    def stop_background_music(self):
        if self.background_music:
            try:
                self.background_music.stop()
            except Exception:
                pass
        self.music_is_playing = False
        self.music_start_perf = None
        self.music_elapsed_offset = 0.0
        if self.ui_manager and self.background_music_file:
            self.ui_manager.set_music_status(f'Music: stopped ({self.background_music_file})', ok=True)

    def _music_elapsed(self):
        if not self.music_is_playing or self.music_start_perf is None:
            return None
        return (time.perf_counter() - self.music_start_perf) + self.music_elapsed_offset

    def init_game(self):
        """Initialize all game components"""
        # Load high score
        try:
            with open(self._highscore_path(), 'r') as f:
                self.high_score = int(f.read())
        except:
            self.high_score = 0

        # Add background
        self.background = Background()
        self.add_widget(self.background)

        # Add ground
        self.ground = Ground()
        self.add_widget(self.ground)

        # Add particle system
        self.particle_system = ParticleSystem()
        self.add_widget(self.particle_system)

        # Create and add player
        self.player = EnhancedPlayer()
        self.add_widget(self.player)

        # Add UI manager
        self.ui_manager = UIManager()
        self.add_widget(self.ui_manager)

        # Gate gameplay until user logs in or creates an account.
        self.show_auth_screen()

    def show_instruction_screen(self):
        if self.instruction_screen:
            return
        self.instruction_screen = InstructionScreen()
        self.add_widget(self.instruction_screen)

    def hide_instruction_screen(self):
        if self.instruction_screen:
            self.remove_widget(self.instruction_screen)
            self.instruction_screen = None
            self.show_instructions = False
            # When starting fresh, spawn the first obstacle soon.
            if self.score == 0 and not self.obstacles and not self.power_ups:
                self.time_elapsed = 0.0
                self.game_speed = self.base_game_speed
                self.speed_multiplier = 1.0
                self.last_obstacle_type = None
                self.consecutive_lasers = 0
                self.obstacle_spawn_timer = random.uniform(0.25, 0.6)
                self.powerup_spawn_timer = random.uniform(6.0, 10.0)
                # Start music only when the player begins a new run.
                self.start_background_music()

    def _on_keyboard_closed(self):
        if self._keyboard:
            try:
                self._keyboard.unbind(on_key_down=self._on_key_down)
            except Exception:
                pass
        self._keyboard = None

    def _on_key_down(self, keyboard, keycode, text, modifiers):
        # Let auth screen consume keyboard input while active.
        if self.auth_screen or self.difficulty_screen:
            return False

        key = keycode[1]

        # Toggle instructions with H key
        if key == 'h':
            if self.show_instructions:
                self.hide_instruction_screen()
            else:
                self.show_instruction_screen()
                self.show_instructions = True
            return True

        # Jump with space (Kivy often reports this as 'spacebar')
        if key in ('space', 'spacebar'):
            if self.show_instructions:
                self.hide_instruction_screen()

            if not self.game_over and self.player and self.jump_cooldown <= 0:
                if self.player.jump():
                    self.play_sound('jump')
                    # Jump particles
                    if self.particle_system:
                        self.particle_system.emit(
                            (self.player.x, self.player.y - 10),
                            (1, 1, 0),
                            8
                        )
                    # Prevent key-repeat from causing rapid re-jumps.
                    self.jump_cooldown = 10 / 60.0
            elif self.game_over:
                self.restart_game()

        # Restart with R
        elif key == 'r' and self.game_over:
            self.restart_game()

        return True

    def on_touch_down(self, touch):
        # Keep touch flow available for login/signup UI.
        if self.auth_screen or self.difficulty_screen:
            return super().on_touch_down(touch)

        # Allow mouse/touch to start + jump (useful if keyboard focus fails)
        if self.show_instructions:
            self.hide_instruction_screen()

        if self.game_over:
            self.restart_game()
            return True

        if self.player and not self.game_over:
            if self.jump_cooldown <= 0 and self.player.jump():
                self.play_sound('jump')
                if self.particle_system:
                    self.particle_system.emit(
                        (self.player.x, self.player.y - 10),
                        (1, 1, 0),
                        8
                    )
                self.jump_cooldown = 10 / 60.0
            return True

        return super().on_touch_down(touch)

    def _difficulty_factor(self):
        """
        Returns a [0..1] difficulty value based on time and score.
        Used to ramp spawn rate and obstacle speed over a run.
        """
        # Time-based ramp keeps difficulty from stalling on low scores.
        time_factor = min(1.0, self.time_elapsed / 120.0)
        # Score-based ramp reacts to player performance.
        score_factor = min(1.0, self.score / 900.0)
        return max(time_factor, score_factor)

    def _next_obstacle_delay(self, difficulty):
        # Spawn interval shrinks as difficulty increases (but keeps a floor).
        low = 0.85 - 0.30 * difficulty
        high = 1.55 - 0.50 * difficulty
        scale = self.mode_config.get('obstacle_delay_scale', 1.0)
        return max(0.3, random.uniform(low, high) * scale)

    def _next_powerup_delay(self, difficulty):
        # Power-ups become slightly more frequent at higher difficulty.
        low = 7.0 - 0.8 * difficulty
        high = 12.0 - 2.0 * difficulty
        scale = self.mode_config.get('powerup_delay_scale', 1.0)
        return max(2.8, random.uniform(low, high) * scale)

    def _choose_obstacle_type(self, difficulty):
        # Base weights shift towards lasers as difficulty increases,
        # but the game stays fair by preventing laser streaks.
        spike_weight = 0.52 - 0.12 * difficulty
        saw_weight = 0.28
        laser_weight = 0.08 + 0.22 * difficulty
        hopper_weight = 0.0
        meteor_weight = 0.0

        if self.mode_config.get('allow_hopper'):
            hopper_weight = 0.12 + 0.08 * difficulty
        if self.mode_config.get('allow_meteor'):
            meteor_weight = 0.10 + 0.12 * difficulty

        # No back-to-back lasers (keeps patterns readable).
        if self.last_obstacle_type == 'laser' or self.consecutive_lasers >= 1:
            laser_weight = 0.0
        if not self.mode_config.get('laser_allowed', True):
            laser_weight = 0.0

        # If lasers are temporarily disabled, redistribute some probability.
        remaining = spike_weight + saw_weight + laser_weight + hopper_weight + meteor_weight
        if remaining <= 0.001:
            return 'spike'

        weights = [spike_weight, saw_weight, laser_weight, hopper_weight, meteor_weight]
        obstacle_type = random.choices(['spike', 'saw', 'laser', 'hopper', 'meteor'], weights=weights)[0]
        return obstacle_type

    def spawn_obstacle(self):
        if self.game_over or not self.player or self.show_instructions:
            return

        difficulty = self._difficulty_factor()
        obstacle_type = self._choose_obstacle_type(difficulty)

        if obstacle_type == 'spike':
            obstacle = SpikeObstacle()
        elif obstacle_type == 'saw':
            obstacle = SawObstacle()
        elif obstacle_type == 'hopper':
            obstacle = HopperObstacle()
        elif obstacle_type == 'meteor':
            obstacle = MeteorObstacle()
        else:
            obstacle = LaserObstacle()

        # Apply difficulty speed and any active power-up multiplier.
        obstacle.speed = self.game_speed * self.speed_multiplier

        self.obstacles.append(obstacle)
        self.add_widget(obstacle)

        self.last_obstacle_type = obstacle_type
        if obstacle_type == 'laser':
            self.consecutive_lasers += 1
        else:
            self.consecutive_lasers = 0

        # Hard feature: chance to spawn an extra quick hazard.
        extra_chance = self.mode_config.get('extra_spawn_chance', 0.0)
        if random.random() < extra_chance and obstacle_type != 'meteor':
            bonus_type = random.choice(['spike', 'saw', 'hopper'] if self.mode_config.get('allow_hopper') else ['spike', 'saw'])
            if bonus_type == 'spike':
                bonus = SpikeObstacle()
            elif bonus_type == 'saw':
                bonus = SawObstacle()
            else:
                bonus = HopperObstacle()
            bonus.x += random.uniform(110, 180)
            bonus.speed = self.game_speed * self.speed_multiplier * 1.04
            self.obstacles.append(bonus)
            self.add_widget(bonus)

    def spawn_powerup(self):
        if self.game_over or self.power_up_active or not self.player or self.show_instructions:
            return

        power_type = random.choice(['speed', 'invincibility', 'slowmo'])
        powerup = PowerUp(power_type)
        powerup.speed = self.game_speed * self.speed_multiplier

        # Small additional reachability clamp (defensive, even if PowerUp changes later).
        powerup.y = random.randint(260, 320)
        powerup.update_canvas()

        self.power_ups.append(powerup)
        self.add_widget(powerup)

    def update(self, dt):
        # Update jump cooldown (seconds, time-based for consistent input feel)
        if self.jump_cooldown > 0:
            self.jump_cooldown -= dt

        if not self.game_over and self.player and not self.show_instructions:
            # Difficulty ramp + timed spawns (gamefeel tuning)
            music_elapsed = self._music_elapsed()
            if music_elapsed is not None:
                self.time_elapsed = music_elapsed
            else:
                self.time_elapsed += dt
            difficulty = self._difficulty_factor()
            self.game_speed = self.base_game_speed + difficulty * self.mode_config.get('ramp_speed', 5.0)

            self.obstacle_spawn_timer -= dt
            if self.obstacle_spawn_timer <= 0:
                self.spawn_obstacle()
                self.obstacle_spawn_timer = self._next_obstacle_delay(difficulty)

            # Power-ups are paused while an effect is active.
            self.powerup_spawn_timer -= dt
            if self.powerup_spawn_timer <= 0:
                if not self.power_up_active:
                    self.spawn_powerup()
                self.powerup_spawn_timer = self._next_powerup_delay(difficulty)

            # Update background
            if self.background:
                self.background.update(dt)

            # Update trail
            self.trail_timer += dt
            if self.trail_timer > 0.05:
                self.trail_timer = 0
                trail = self.player.add_trail()
                if trail:
                    self.add_widget(trail)

            if self.player.trail:
                self.player.update_trail(dt)

            # Update power-up timer
            if self.power_up_active:
                self.power_up_timer -= dt
                if self.power_up_timer <= 0:
                    self.deactivate_power_up()
                elif self.ui_manager:
                    self.ui_manager.show_power_up(
                        self.power_up_type,
                        self.power_up_timer
                    )

            # Update player
            player_result = self.player.update(dt)
            if player_result == "landed" and self.particle_system:
                # Landing particles
                self.particle_system.emit(
                    (self.player.x, self.player.y - 5),
                    (0.5, 0.5, 0.5),
                    5
                )

            # Update obstacles
            for obstacle in self.obstacles[:]:
                obstacle.update(dt)

                # Check collision
                if self.check_collision(self.player, obstacle):
                    if self.player.is_invincible:
                        # Destroy obstacle if invincible
                        self.obstacles.remove(obstacle)
                        self.remove_widget(obstacle)
                        self.score += 10 * self.combo_multiplier
                        self.combo_multiplier = min(3, self.combo_multiplier + 0.5)

                        if self.particle_system:
                            self.particle_system.emit(
                                obstacle.pos,
                                (1, 0, 0),
                                12
                            )
                    else:
                        self.game_over = True
                        self.play_sound('hit')
                        if self.particle_system:
                            self.particle_system.emit(
                                self.player.pos,
                                (1, 1, 1),
                                20
                            )
                        self.show_game_over()
                        return

                # Remove off-screen obstacles and add score
                if obstacle.is_offscreen():
                    self.obstacles.remove(obstacle)
                    self.remove_widget(obstacle)
                    self.score += 5 * self.combo_multiplier
                    self.obstacles_passed += 1

                    # Combo bonus
                    if self.obstacles_passed % 10 == 0:
                        self.combo_multiplier = min(3, self.combo_multiplier + 0.5)
                        self.play_sound('combo')
                        if self.particle_system:
                            self.particle_system.emit(
                                (self.player.x + 50, self.player.y),
                                (1, 1, 0),
                                15
                            )

            # Update power-ups
            for powerup in self.power_ups[:]:
                powerup.update(dt)

                if self.check_collision(self.player, powerup):
                    self.activate_power_up(powerup.power_type)
                    self.play_sound('collect' if powerup.power_type != 'invincibility' else 'powerup')
                    if self.particle_system:
                        self.particle_system.emit(
                            powerup.pos,
                            (0, 1, 0) if powerup.power_type == 'speed' else (1, 1,
                                                                             1) if powerup.power_type == 'invincibility' else (
                                0, 0, 1),
                            15
                        )
                    self.power_ups.remove(powerup)
                    self.remove_widget(powerup)

                if powerup.is_offscreen():
                    self.power_ups.remove(powerup)
                    self.remove_widget(powerup)

            # Update UI
            if self.ui_manager:
                self.ui_manager.update_score(self.score, self.high_score)

            # Update high score
            if self.score > self.high_score:
                self.high_score = self.score
                # Save high score
                with open(self._highscore_path(), 'w') as f:
                    f.write(str(self.score))

    def check_collision(self, player, obj):
        if isinstance(obj, LaserObstacle) and not obj.active:
            return False

        return (player.x < obj.x + obj.width and
                player.x + player.width > obj.x and
                player.y < obj.y + obj.height and
                player.y + player.height > obj.y)

    def activate_power_up(self, power_type):
        self.power_up_active = True
        self.power_up_type = power_type
        self.power_up_timer = 5.0

        if self.player:
            if power_type == "speed":
                self.player.color = [0, 1, 0]
                self.player.is_speed_boosted = True
                # Make obstacles/power-ups move faster relative to the ramp.
                self.speed_multiplier = 2.0
            elif power_type == "invincibility":
                self.player.is_invincible = True
                self.player.color = [1, 1, 1]
            elif power_type == "slowmo":
                self.player.color = [0, 0, 1]
                self.player.is_slowed = True
                # Make obstacles/power-ups move slower relative to the ramp.
                self.speed_multiplier = 0.5

            self.player.update_canvas()
            # Apply the current multiplier immediately to on-screen objects.
            for obstacle in self.obstacles:
                obstacle.speed = self.game_speed * self.speed_multiplier
            for powerup in self.power_ups:
                powerup.speed = self.game_speed * self.speed_multiplier

    def deactivate_power_up(self):
        self.power_up_active = False
        self.power_up_type = ''
        self.speed_multiplier = 1.0

        if self.player:
            self.player.is_invincible = False
            self.player.is_speed_boosted = False
            self.player.is_slowed = False
            self.player.color = [1, 0.8, 0]
            self.player.update_canvas()

        if self.ui_manager:
            self.ui_manager.hide_power_up()

        # Reset on-screen object speeds back to the ramp speed.
        for obstacle in self.obstacles:
            obstacle.speed = self.game_speed * self.speed_multiplier
        for powerup in self.power_ups:
            powerup.speed = self.game_speed * self.speed_multiplier

    def show_game_over(self):
        # Save high score
        if self.score > self.high_score:
            with open(self._highscore_path(), 'w') as f:
                f.write(str(self.score))

        # Create game over overlay that covers the full window
        overlay = kivy.uix.floatlayout.FloatLayout(size_hint=(None, None),
                                                   size=kivy.core.window.Window.size,
                                                   pos=(0, 0))

        with overlay.canvas:
            kivy.graphics.Color(0, 0, 0, 0.8)
            bg_rect = kivy.graphics.Rectangle(pos=overlay.pos, size=overlay.size)

        game_over_label = kivy.uix.label.Label(
            text=f'[b][size=60]GAME OVER![/size][/b]\n\n'
                 f'Score: [color=00ff00]{self.score}[/color]\n'
                 f'Best: [color=ffff00]{self.high_score}[/color]\n\n'
                 f'Obstacles Passed: {self.obstacles_passed}\n'
                 f'Max Combo: {self.combo_multiplier:.1f}x\n\n'
                 f'Tap anywhere to Restart\n'
                 f'Use CHANGE MODE below to select difficulty',
            markup=True,
            font_size=30,
            size_hint=(1, 1),
            pos_hint={'center_x': 0.5, 'center_y': 0.5},
            color=(1, 1, 1, 1),
            halign='center',
            valign='middle',
            text_size=(overlay.width * 0.9, overlay.height)
        )

        overlay.add_widget(game_over_label)
        self.add_widget(overlay)
        self.game_over_overlay = overlay
        self._game_over_bg_rect = bg_rect
        self._game_over_label = game_over_label

        # Game over actions
        btn_w = 210
        btn_h = 48
        y = 40

        logout_btn = kivy.uix.button.Button(
            text='LOGOUT',
            size_hint=(None, None),
            size=(btn_w, btn_h),
            pos=(overlay.width * 0.25 - btn_w / 2, y),
            background_color=(0.85, 0.2, 0.2, 1),
        )
        mode_btn = kivy.uix.button.Button(
            text='CHANGE MODE',
            size_hint=(None, None),
            size=(btn_w, btn_h),
            pos=(overlay.width * 0.75 - btn_w / 2, y),
            background_color=(0.2, 0.45, 0.85, 1),
        )

        logout_btn.bind(on_press=lambda *_: self._logout_to_auth())
        mode_btn.bind(on_press=lambda *_: self._change_mode_from_game_over())

        overlay.add_widget(logout_btn)
        overlay.add_widget(mode_btn)
        self._game_over_logout_btn = logout_btn
        self._game_over_mode_btn = mode_btn

        # Keep overlay centered/covered if anything resizes
        overlay.bind(pos=self._update_game_over_layout, size=self._update_game_over_layout)
        kivy.core.window.Window.bind(size=self._update_game_over_layout)
        self._update_game_over_layout()
        # Stop music when the run ends; restart will sync from the beginning.
        self.stop_background_music()

    def _update_game_over_layout(self, *args):
        if not hasattr(self, 'game_over_overlay'):
            return
        overlay = self.game_over_overlay
        overlay.pos = (0, 0)
        overlay.size = kivy.core.window.Window.size
        if hasattr(self, '_game_over_bg_rect'):
            self._game_over_bg_rect.pos = overlay.pos
            self._game_over_bg_rect.size = overlay.size
        if hasattr(self, '_game_over_label'):
            self._game_over_label.text_size = (overlay.width * 0.9, overlay.height)

        # Keep buttons anchored at the bottom.
        if hasattr(self, '_game_over_logout_btn') and self._game_over_logout_btn:
            self._game_over_logout_btn.pos = (overlay.width * 0.25 - self._game_over_logout_btn.width / 2, 40)
        if hasattr(self, '_game_over_mode_btn') and self._game_over_mode_btn:
            self._game_over_mode_btn.pos = (overlay.width * 0.75 - self._game_over_mode_btn.width / 2, 40)

    def _remove_game_over_overlay(self):
        if hasattr(self, 'game_over_overlay'):
            try:
                self.remove_widget(self.game_over_overlay)
            except Exception:
                pass
            self.game_over_overlay = None

        # Remove refs + unbind resize handler
        if hasattr(self, '_game_over_bg_rect'):
            self._game_over_bg_rect = None
        if hasattr(self, '_game_over_label'):
            self._game_over_label = None
        if hasattr(self, '_game_over_logout_btn'):
            self._game_over_logout_btn = None
        if hasattr(self, '_game_over_mode_btn'):
            self._game_over_mode_btn = None

        try:
            kivy.core.window.Window.unbind(size=self._update_game_over_layout)
        except Exception:
            pass

    def _reset_run_state(self):
        # Clear all obstacles and power-ups.
        for obj in self.obstacles + self.power_ups:
            try:
                self.remove_widget(obj)
            except Exception:
                pass
        self.obstacles.clear()
        self.power_ups.clear()

        # Clear trails.
        if self.player and getattr(self.player, 'trail', None):
            for trail in list(self.player.trail):
                try:
                    self.remove_widget(trail)
                except Exception:
                    pass
            self.player.trail.clear()

        # Reset player.
        if self.player:
            self.player.y = 250
            self.player.velocity_y = 0
            self.player.is_jumping = False
            self.player.is_on_ground = True
            self.player.is_invincible = False
            self.player.is_speed_boosted = False
            self.player.is_slowed = False
            self.player.color = [1, 0.8, 0]
            self.player.jump_strength = self.mode_config.get('jump_strength', 15.0)
            self.player.update_canvas()

        # Reset game state.
        self.score = 0
        self.game_over = False
        self.time_elapsed = 0.0
        self.obstacle_spawn_timer = random.uniform(0.25, 0.6)
        self.powerup_spawn_timer = random.uniform(6.0, 10.0)
        self.last_obstacle_type = None
        self.consecutive_lasers = 0
        self.power_up_active = False
        self.power_up_type = ''
        self.jump_cooldown = 0
        self.combo_multiplier = 1
        self.obstacles_passed = 0

        # Ensure we don't start spawning until user hides instructions.
        self.show_instructions = True

    def _logout_to_auth(self):
        # Stop progression tied to music timeline.
        self.stop_background_music()

        # Reset run + remove overlays.
        self._remove_game_over_overlay()
        self.hide_instruction_screen()

        # Clear difficulty/auth state.
        if self.difficulty_screen:
            try:
                self.remove_widget(self.difficulty_screen)
            except Exception:
                pass
            self.difficulty_screen = None

        self.current_user = None
        self.auth_screen = None

        self._reset_run_state()
        self.show_auth_screen()

    def _change_mode_from_game_over(self):
        # Stop music so next run can restart in sync.
        self.stop_background_music()

        self._remove_game_over_overlay()
        self.hide_instruction_screen()

        # Reset the run but keep the logged-in account.
        self._reset_run_state()
        self.show_difficulty_screen()

    def restart_game(self):
        # Clear all obstacles and power-ups
        for obj in self.obstacles + self.power_ups:
            self.remove_widget(obj)
        self.obstacles.clear()
        self.power_ups.clear()

        # Clear trails
        if self.player and self.player.trail:
            for trail in self.player.trail:
                self.remove_widget(trail)
            self.player.trail.clear()

        # Reset player
        if self.player:
            self.player.y = 250
            self.player.velocity_y = 0
            self.player.is_jumping = False
            self.player.is_on_ground = True
            self.player.is_invincible = False
            self.player.is_speed_boosted = False
            self.player.is_slowed = False
            self.player.jump_strength = self.mode_config.get('jump_strength', 15.0)
            self.player.color = [1, 0.8, 0]
            self.player.update_canvas()

        # Reset game state
        self.score = 0
        self.game_over = False
        self.base_game_speed = self.mode_config.get('base_speed', 6.0)
        self.game_speed = self.base_game_speed
        self.speed_multiplier = 1.0
        self.time_elapsed = 0.0
        self.obstacle_spawn_timer = random.uniform(0.25, 0.6)
        self.powerup_spawn_timer = random.uniform(6.0, 10.0)
        self.last_obstacle_type = None
        self.consecutive_lasers = 0
        self.power_up_active = False
        self.power_up_type = ''
        self.jump_cooldown = 0
        self.combo_multiplier = 1
        self.obstacles_passed = 0

        # Remove game over overlay
        if hasattr(self, 'game_over_overlay'):
            self.remove_widget(self.game_over_overlay)
            if hasattr(self, '_game_over_bg_rect'):
                delattr(self, '_game_over_bg_rect')
            if hasattr(self, '_game_over_label'):
                delattr(self, '_game_over_label')
            try:
                kivy.core.window.Window.unbind(size=self._update_game_over_layout)
            except Exception:
                pass

        # Hide power-up label
        if self.ui_manager:
            self.ui_manager.hide_power_up()

        # Restart music to keep gameplay progression tied to the audio timeline.
        self.start_background_music()


class EnhancedGeometricDashApp(kivy.app.App):
    title = 'Geometric Dash'

    def get_application_name(self):
        return self.title

    def build(self):
        return EnhancedGeometricDashGame()


if __name__ == '__main__':
    EnhancedGeometricDashApp().run()