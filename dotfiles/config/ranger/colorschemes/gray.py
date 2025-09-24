from ranger.gui.colorscheme import ColorScheme
from ranger.gui.color import *

class GrayScheme(ColorScheme):
    progress_bar_color = 7

    def use(self, context):
        fg, bg, attr = default_colors

        if context.reset:
            return default_colors

        if context.inactive_pane:
            fg = 8  # темно-серый

        if context.directory:
            fg = 7  # светло-серый

        if context.selected:
            bg = 8
            fg = 15

        if context.marked:
            fg = 7

        # Иконки — серые
        if context.image or context.media or context.container:
            fg = 7

        # Можно добавить больше условий по необходимости

        return fg, bg, attr
