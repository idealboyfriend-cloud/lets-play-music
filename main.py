def on_button_pressed_a():
    music.play(music.create_sound_expression(WaveShape.SQUARE,
            3048,
            1,
            255,
            0,
            200,
            SoundExpressionEffect.NONE,
            InterpolationCurve.CURVE),
        music.PlaybackMode.UNTIL_DONE)
input.on_button_pressed(Button.A, on_button_pressed_a)

def on_button_pressed_ab():
    music.set_volume(123)
    for index in range(2):
        music.play(music.string_playable("C C G G A A G - ", 120),
            music.PlaybackMode.UNTIL_DONE)
        music.play(music.string_playable("F F E E D D C - ", 120),
            music.PlaybackMode.UNTIL_DONE)
        music.play(music.string_playable("G G F F E E D - ", 120),
            music.PlaybackMode.UNTIL_DONE)
        music.play(music.string_playable("G G F F E E D - ", 120),
            music.PlaybackMode.UNTIL_DONE)
        music.play(music.string_playable("C C G G A A G - ", 120),
            music.PlaybackMode.UNTIL_DONE)
        music.play(music.string_playable("F F E E D D C - ", 120),
            music.PlaybackMode.UNTIL_DONE)
input.on_button_pressed(Button.AB, on_button_pressed_ab)

def on_button_pressed_b():
    music.play(music.create_sound_expression(WaveShape.NOISE,
            500,
            499,
            255,
            0,
            200,
            SoundExpressionEffect.NONE,
            InterpolationCurve.LINEAR),
        music.PlaybackMode.UNTIL_DONE)
input.on_button_pressed(Button.B, on_button_pressed_b)

def on_logo_touched():
    music.play(music.create_sound_expression(WaveShape.SQUARE,
            400,
            600,
            255,
            0,
            200,
            SoundExpressionEffect.WARBLE,
            InterpolationCurve.LINEAR),
        music.PlaybackMode.UNTIL_DONE)
input.on_logo_event(TouchButtonEvent.TOUCHED, on_logo_touched)

def on_logo_released():
    music.play(music.create_sound_expression(WaveShape.NOISE,
            523,
            1,
            255,
            0,
            100,
            SoundExpressionEffect.WARBLE,
            InterpolationCurve.LOGARITHMIC),
        music.PlaybackMode.UNTIL_DONE)
input.on_logo_event(TouchButtonEvent.RELEASED, on_logo_released)

basic.show_leds("""
    . . . . .
    . # . # .
    # # . # #
    . # . # .
    . . . . .
    """)