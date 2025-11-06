input.onButtonPressed(Button.A, function () {
    music.play(music.createSoundExpression(WaveShape.Square, 3048, 1, 255, 0, 200, SoundExpressionEffect.None, InterpolationCurve.Curve), music.PlaybackMode.UntilDone)
})
input.onButtonPressed(Button.AB, function () {
    music.setVolume(123)
    for (let index = 0; index < 2; index++) {
        music.play(music.stringPlayable("C C G G A A G - ", 120), music.PlaybackMode.UntilDone)
        music.play(music.stringPlayable("F F E E D D C - ", 120), music.PlaybackMode.UntilDone)
        music.play(music.stringPlayable("G G F F E E D - ", 120), music.PlaybackMode.UntilDone)
        music.play(music.stringPlayable("G G F F E E D - ", 120), music.PlaybackMode.UntilDone)
        music.play(music.stringPlayable("C C G G A A G - ", 120), music.PlaybackMode.UntilDone)
        music.play(music.stringPlayable("F F E E D D C - ", 120), music.PlaybackMode.UntilDone)
    }
})
input.onButtonPressed(Button.B, function () {
    music.play(music.createSoundExpression(WaveShape.Noise, 500, 499, 255, 0, 200, SoundExpressionEffect.None, InterpolationCurve.Linear), music.PlaybackMode.UntilDone)
})
input.onLogoEvent(TouchButtonEvent.Touched, function () {
    music.play(music.createSoundExpression(WaveShape.Square, 400, 600, 255, 0, 200, SoundExpressionEffect.Warble, InterpolationCurve.Linear), music.PlaybackMode.UntilDone)
})
input.onLogoEvent(TouchButtonEvent.Released, function () {
    music.play(music.createSoundExpression(WaveShape.Noise, 523, 1, 255, 0, 100, SoundExpressionEffect.Warble, InterpolationCurve.Logarithmic), music.PlaybackMode.UntilDone)
})
basic.showLeds(`
    . . . . .
    . # . # .
    # # . # #
    . # . # .
    . . . . .
    `)
