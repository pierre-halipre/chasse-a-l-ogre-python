"""Copyright 2026 Pierre Halipré

This file is part of Chasse à l’ogre.

Chasse à l’ogre is free software: you can redistribute it and/or modify it
under the terms of the GNU General Public License as published by the Free
Software Foundation, either version 3 of the License, or (at your option) any
later version.

Chasse à l’ogre is distributed in the hope that it will be useful, but WITHOUT
ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS
FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.

You should have received a copy of the GNU General Public License along with
Chasse à l’ogre. If not, see <https://www.gnu.org/licenses/>.
"""

from tool import Event
from clock import Clock
from design import Design
from text import Text
from graphic import Graphic
from music import Music


class Device:
    def __init__(self, w_screen: int, h_screen: int, frame_rate: int) -> None:
        self.design = Design()

        self.graphic = Graphic(w_screen, h_screen)
        self.text = Text()
        self.music = Music()

        self.event = Event()
        self.clock = Clock(frame_rate)

        self.graphic.fill()

        self.add_mode_0()
        self.add_mode_1()
        self.add_mode_2()
        self.add_mode_3()

        self.graphic.change_window(self.design)
        self.music.change_volume(self.design)

    def add_mode_0(self) -> None:
        self.design.folders.add("mode_0")

        self.text.fill("texts_0")

        self.graphic.add_caption("Chasse à l'ogre", "caption_0")

        self.graphic.frame.font.fill("font_0", 41)
        self.graphic.frame.pen.fill("pen_0", 6)
        self.graphic.frame.border.fill("frame_0", 1)

        self.graphic.menu.panel.fill("panel_0", 1)
        self.graphic.menu.buttons.fill("buttons_0", 1)

        game = self.graphic.game
        game.board.fill("kingdom_0", 4)
        game.characters.logger.fill("wizard_0", 4)
        game.characters.zombie.fill("monster_0_0", 4)
        game.characters.vampire.fill("monster_0_1", 4)
        game.characters.skeleton.fill("monster_0_2", 4)
        game.characters.ghost.fill("monster_0_3", 4)
        game.characters.deer.fill("human_0_0", 4)
        game.characters.rabbit.fill("human_0_1", 4)
        game.cherry.fill("spell_0", 4)
        game.fence.fill("barricade_0", 3)

        self.music.fill(self.design)

        menu = self.music.menu
        menu.theme.fill("theme_0", 1)
        menu.buttons_pause.fill("buttons_pause_0", 0.5)
        menu.buttons_resume.fill("buttons_resume_0", 0.5)

        self.music.game.logger_come.fill("wizard_come_0", 0.5)
        self.music.game.logger_leave.fill("wizard_leave_0", 0.5)
        self.music.game.friend_fall.fill("human_fall_0", 0.25)
        self.music.game.enemy_fall.fill("monster_fall_0", 0.25)
        self.music.game.friend_come.fill("human_come_0", 0.25)
        self.music.game.enemy_come.fill("monster_come_0", 0.25)

    def add_mode_1(self) -> None:
        self.design.folders.add("mode_1")

        self.text.fill("texts_1")

        self.graphic.add_caption("Ulysse le magicien", "caption_1")

        self.graphic.frame.font.fill("font_1", 41)
        self.graphic.frame.pen.fill("pen_1", 6)
        self.graphic.frame.border.fill("frame_1", 1)

        self.graphic.menu.panel.fill("panel_1", 1)
        self.graphic.menu.buttons.fill("buttons_1", 1)

        game = self.graphic.game
        game.board.fill("kingdom_1", 1)
        game.characters.logger.fill("wizard_1", 3)
        game.characters.zombie.fill("monster_1_0", 3)
        game.characters.vampire.fill("monster_1_1", 3)
        game.characters.skeleton.fill("monster_1_2", 3)
        game.characters.ghost.fill("monster_1_3", 3)
        game.characters.deer.fill("human_1_0", 3)
        game.characters.rabbit.fill("human_1_1", 3)
        game.cherry.fill("spell_1", 5)
        game.fence.fill("barricade_1", 3)

        self.music.fill(self.design)

        menu = self.music.menu
        menu.theme.fill("theme_1", 0.75)
        menu.buttons_pause.fill("buttons_pause_1", 0.75)
        menu.buttons_resume.fill("buttons_resume_1", 0.75)

        self.music.game.logger_come.fill("wizard_come_1", 0.75)
        self.music.game.logger_leave.fill("wizard_leave_1", 0.75)
        self.music.game.friend_fall.fill("human_fall_1", 0.25)
        self.music.game.enemy_fall.fill("monster_fall_1", 0.25)
        self.music.game.friend_come.fill("human_come_1", 0.25)
        self.music.game.enemy_come.fill("monster_come_1", 0.25)

    def add_mode_2(self) -> None:
        self.design.folders.add("mode_2")

        self.text.fill("texts_2")

        self.graphic.add_caption("Marnie la sorcière", "caption_2")

        self.graphic.frame.font.fill("font_2", 41)
        self.graphic.frame.pen.fill("pen_2", 6)
        self.graphic.frame.border.fill("frame_2", 1)

        self.graphic.menu.panel.fill("panel_2", 1)
        self.graphic.menu.buttons.fill("buttons_2", 1)

        game = self.graphic.game
        game.board.fill("kingdom_2", 1)
        game.characters.logger.fill("wizard_2", 4)
        game.characters.zombie.fill("monster_2_0", 4)
        game.characters.vampire.fill("monster_2_1", 4)
        game.characters.skeleton.fill("monster_2_2", 4)
        game.characters.ghost.fill("monster_2_3", 4)
        game.characters.deer.fill("human_2_0", 4)
        game.characters.rabbit.fill("human_2_1", 4)
        game.cherry.fill("spell_2", 2)
        game.fence.fill("barricade_2", 3)

        self.music.fill(self.design)

        menu = self.music.menu
        menu.theme.fill("theme_2", 0.75)
        menu.buttons_pause.fill("buttons_pause_2", 1)
        menu.buttons_resume.fill("buttons_resume_2", 1)

        self.music.game.logger_come.fill("wizard_come_2", 0.5)
        self.music.game.logger_leave.fill("wizard_leave_2", 0.5)
        self.music.game.friend_fall.fill("human_fall_2", 0.5)
        self.music.game.enemy_fall.fill("monster_fall_2", 0.5)
        self.music.game.friend_come.fill("human_come_2", 0.5)
        self.music.game.enemy_come.fill("monster_come_2", 0.5)

    def add_mode_3(self) -> None:
        self.design.folders.add("mode_3")

        self.text.fill("texts_3")

        self.graphic.add_caption("Tonton le bûcheron", "caption_3")

        self.graphic.frame.font.fill("font_3", 41)
        self.graphic.frame.pen.fill("pen_3", 6)
        self.graphic.frame.border.fill("frame_3", 1)

        self.graphic.menu.panel.fill("panel_3", 1)
        self.graphic.menu.buttons.fill("buttons_3", 1)

        game = self.graphic.game
        game.board.fill("kingdom_3", 3)
        game.characters.logger.fill("wizard_3", 3)
        game.characters.zombie.fill("monster_3_0", 3)
        game.characters.vampire.fill("monster_3_1", 3)
        game.characters.skeleton.fill("monster_3_2", 3)
        game.characters.ghost.fill("monster_3_3", 3)
        game.characters.deer.fill("human_3_0", 3)
        game.characters.rabbit.fill("human_3_1", 3)
        game.cherry.fill("spell_3", 3)
        game.fence.fill("barricade_3", 3)

        self.music.fill(self.design)

        menu = self.music.menu
        menu.theme.fill("theme_3", 1)
        menu.buttons_pause.fill("buttons_pause_3", 1)
        menu.buttons_resume.fill("buttons_resume_3", 1)

        self.music.game.logger_come.fill("wizard_come_3", 1)
        self.music.game.logger_leave.fill("wizard_leave_3", 1)
        self.music.game.friend_fall.fill("human_fall_3", 1)
        self.music.game.enemy_fall.fill("monster_fall_3", 1)
        self.music.game.friend_come.fill("human_come_3", 1)
        self.music.game.enemy_come.fill("monster_come_3", 1)
