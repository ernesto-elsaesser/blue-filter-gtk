#!/usr/bin/python3

import os
import gi

gi.require_version('Gtk', '3.0')
from gi.repository import Gtk


LEVELS = [0.1, 0.25, 0.5, 1.0]


class MainWindow(Gtk.Window):

    def __init__(self):

        super().__init__(title="Blue Light")

        self.level = 1.0
        
        self.set_border_width(15)

        self.connect("destroy", Gtk.main_quit)

        hbox = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=20)

        for level in LEVELS:
            button = Gtk.Button(label=f"{level:.0%}")
            button.level = level
            button.connect("clicked", self.on_click)
            hbox.pack_start(button, expand=False, fill=False, padding=0)

        self.add(hbox)

    def on_click(self, widget):

        cmd = f"xrandr --output $o --gamma 1:1:{widget.level}"
        loop = f"for o in $(xrandr | awk '/ connected / {{print $1}}'); do {cmd}; done"
        os.system(loop)


if __name__ == "__main__":

    win = MainWindow()
    win.show_all()
    Gtk.main()