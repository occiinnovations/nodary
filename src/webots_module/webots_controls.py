from . import webots_functions as wf


WEBOTS_CONTROL_DICT = {

    80: (wf.play_webots, "play_webots"),
    81: (wf.pause_webots, "pause_webots"),
    82: (wf.reset_webots_sim, "reset_webots_sim")

}
