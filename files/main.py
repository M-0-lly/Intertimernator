# "Intertimernator" – a small TUI-Interval-Timer
# Copyright (C) 2026 Tom Steinbach
#
# This program is free software: you can redistribute it and/or modify
# it under the terms of the GNU General Public License as published
# by the Free Software Foundation, version 3.
#
# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.
# See the GNU General Public License for more details.
#
# You should have received a copy of the GNU General Public License
# along with this program. If not, see https://www.gnu.org/licenses/.




from pathlib import Path
import sys
import subprocess
from textual.widgets import Button, Static, Input, TextArea
from textual.app import App, Screen, ComposeResult
from textual.containers import Container, Horizontal





class Mainscreen(Screen):

    CSS = """
        Button {
            background: darkred;
            color: white;
        }
        Button:hover {
            background: red;
            color: white;
        }
        #interface {
            align: center middle;
        } 
        #headline {
            text-align: center;
            color: red;
        }
        #desc {
            text-align: center;
        }
        """



    # Sets the timer to none when the app is mounted
    def __init__(self) -> None:
        super().__init__()
        self.timer = None



    # Composition of the app
    def compose(self):

        headline = r"""
             (                                                                                   
     )╲ )           )               )                                        )           
    (()╱(        ( ╱(   (   (    ( ╱( (      )      (   (              )  ( ╱(      (    
     ╱(_)) (     )╲()) ))╲  )(   )╲()))╲    (      ))╲  )(    (     ( ╱(  )╲()) (   )(   
    (_))   )╲ ) (_))╱ ╱((_)(()╲ (_))╱((_)   )╲  ' ╱((_)(()╲   )╲ )  )(_))(_))╱  )╲ (()╲  
    │_ _│ _(_╱( │ │_ (_))   ((_)│ │_  (_) _((_)) (_))   ((_) _(_╱( ((_)_ │ │_  ((_) ((_) 
     │ │ │ ' ╲))│  _│╱ ─_) │ '_││  _│ │ ││ '  ╲()╱ ─_) │ '_││ ' ╲))╱ _` ││  _│╱ _ ╲│ '_│ 
│___││_││_│  ╲__│╲___│ │_│   ╲__│ │_││_│_│_│ ╲___│ │_│  │_││_│ ╲__,_│ ╲__│╲___╱│_│
"""

        yield Static(headline + "\nby M-0-lly\n\n", id="headline")
        yield Static("An interval Timer, to remind you of anything!\n\nHit 'Settings' to configure the intervals.", id="desc")
        yield Container(
            Button("Start timer", id="start"),
            Button("Stop timer", id="stop", disabled=True),
            Button("Settings", id="conf"),
            Button("Close App", id="close"), id="interface"
        )



    # Method to run msg.exe as a separate window
    def run_msg(self) -> None:

        app_dir = Path(sys.executable).resolve().parent
        msg_exe = app_dir / "_internal/msg.exe"

        subprocess.Popen(
            [str(msg_exe)],
            creationflags=subprocess.CREATE_NEW_CONSOLE,
        )



    # Method to run msgeditor.exe as a separate window
    def run_msgeditor(self) -> None:

        app_dir = Path(sys.executable).resolve().parent
        msgeditor_exe = app_dir / "_internal/msgeditor.exe"

        subprocess.Popen(
            [str(msgeditor_exe)],
            creationflags=subprocess.CREATE_NEW_CONSOLE,
        )



    # Method to control the Buttons
    def on_button_pressed(self, event: Button.Pressed) -> None:
        button_id = event.button.id

        if button_id == "start":
            interval = Path("_internal/intervals.txt").read_text(
                encoding="utf-8"
            ).strip()

            self.timer = self.set_interval(
                int(interval) * 60,
                self.run_msg,
                pause=True,
            )
            self.timer.resume()

            self.query_one("#start", Button).disabled = True
            self.query_one("#stop", Button).disabled = False

        elif button_id == "stop":
            if self.timer is not None:
                self.timer.stop()

            self.query_one("#start", Button).disabled = False
            self.query_one("#stop", Button).disabled = True

        elif button_id == "conf":
            if self.timer is not None:
                self.timer.stop()

            self.query_one("#start", Button).disabled = False
            self.query_one("#stop", Button).disabled = True
            self.app.push_screen("settings")

        elif button_id == "close":
            self.app.exit()




class Settings(Screen):

    CSS = """
                Screen {
                    align-horizontal: center;
                }
                #headline {
                    color: red;
                    text-align: center;
                }
                #buttons {
                    align: center middle;
                }
                #intervals {
                    align: center middle;
                }
                Button {
                    background: darkred;
                    color: white;
                }
                Button:hover {
                    background: red;
                    color: white;
                }
                Input, TextArea {
                    background: darkred;
                    color: white;
                    border: round #720000;
                }
                #setintervals {
                    align: center middle;
                }
                """



    def compose(self) -> ComposeResult:

        interval = Path("_internal/intervals.txt").read_text(
            encoding="utf-8"
        ).strip()
        interval = int(interval)

        headline = r"""
                 (                                   
         )\ )        )   )                   
        (()/(  (  ( /(( /((        (  (      
         /(_))))\ )\())\())\  (    )\))( (   
        (_)) /((_|_))(_))((_) )\ )((_))\ )\  
        / __(_)) | |_| |_ (_)_(_/( (()(_|(_) 
        \__ Y -_)|  _|  _|| | ' \)) _` |(_-< 
        |___|___| \__|\__||_|_||_|\__, |/__/ 
                                  |___/      """ + "\n"

        yield Static(headline, id="headline")
        yield Input(placeholder="Intervals in Minutes", type="integer", id="intervals")
        yield Horizontal(
            Button("Set", id="set"),
            Static(f"\n  Currently: {interval} minutes", id="current"), id="setintervals"
        )
        yield Static()
        yield TextArea(id="msgeditor", placeholder="Type in your message and hit safe!")
        yield Horizontal(
            Button("Save", id="save"),
            Button("Preview", id="preview"),
            Button("Back", id="cancel"), id="buttons"
        )



    def run_msg(self) -> None:

        app_dir = Path(sys.executable).resolve().parent
        msg_exe = app_dir / "_internal/msg.exe"

        subprocess.Popen(
            [str(msg_exe)],
            creationflags=subprocess.CREATE_NEW_CONSOLE,
        )



    def on_button_pressed(self, event: Button.Pressed):

            if event.button.id == "save":
                msg = self.query_one("#msgeditor", TextArea).text
                Path("_internal/msg.txt").write_text(msg, encoding="utf-8")

            elif event.button.id == "preview":
                self.run_msg()

            elif event.button.id == "cancel":

                self.query_one("#intervals", Input).clear()
                self.query_one("#msgeditor", TextArea).clear()
                self.app.pop_screen()

            elif event.button.id == "set":

                value = self.query_one("#intervals", Input).value

                try:
                    rawvalue = int(value)
                except ValueError:
                    return

                if rawvalue > 0:
                    Path("_internal/intervals.txt").write_text(value, encoding="utf-8")
                else:
                    return

                interval = Path("_internal/intervals.txt").read_text(
                    encoding="utf-8"
                ).strip()
                interval = int(interval)
                self.query_one("#intervals", Input).clear()
                if interval > 1:
                    self.query_one("#current", Static).update(f"\n  Currently: {interval} minutes")
                elif interval == 1:
                    self.query_one("#current", Static).update(f"\n  Currently: {interval} minute")




class Intertimernator(App):
    SCREENS = {
        "mainscreen": Mainscreen,
        "settings": Settings,
    }

    def on_mount(self) -> None:
        self.push_screen("mainscreen")





if __name__ == "__main__":
    Intertimernator().run()
