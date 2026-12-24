from . import webots_functions as wf


WEBOTS_CONTROL_DICT = {

    130: (wf.play_webots, "play_webots"),
    131: (wf.pause_webots, "pause_webots"),
    132: (wf.reset_webots_sim, "reset_webots_sim")

}
