from __future__ import print_function
from reaper_python import *
import tkinter as Tk

CAT_LABEL = "Drum Dynamics"
CAT_CATEGORY = "Tools"
CAT_ORDER = 1

APP_TITLE = "Drum Dynamics"
APP_DESCRIPTION = "Set velocity of selected MIDI notes"

# CAT expects this global
form = None


# -------------------------------------------------
# REAPER HELPERS
# -------------------------------------------------

def get_active_take():
    editor = RPR_MIDIEditor_GetActive()
    if not editor:
        return None
    return RPR_MIDIEditor_GetTake(editor)


def enum_selected_note_indices(take):
    idx = -1
    out = []
    while True:
        idx = RPR_MIDI_EnumSelNotes(take, idx)
        if idx == -1:
            break
        out.append(idx)
    return out


def get_note_fields(take, idx):
    t = RPR_MIDI_GetNote(take, idx, False, False, 0.0, 0.0, 0, 0, 0)
    selected, muted, s, e, ch, p, v = t[-7:]
    return selected, muted, s, e, ch, p, v


def set_note_velocity(take, idx, new_velocity):
    selected, muted, s, e, ch, p, v = get_note_fields(take, idx)

    RPR_MIDI_SetNote(
        take,
        idx,
        bool(selected),
        bool(muted),
        float(s),
        float(e),
        int(ch),
        int(p),
        int(new_velocity),
        False
    )


def apply_velocity(new_velocity):
    take = get_active_take()
    if not take:
        return

    sel = enum_selected_note_indices(take)
    if not sel:
        return

    RPR_Undo_BeginBlock()

    for idx in sel:
        set_note_velocity(take, idx, new_velocity)

    RPR_MIDI_Sort(take)
    RPR_Undo_EndBlock("Drums: Set selected note velocities", -1)


# -------------------------------------------------
# UI CLASS
# -------------------------------------------------

class NoteSelectorUI(object):

    def __init__(self):
        global form
        self.root = Tk.Tk()
        self.root.title(APP_TITLE)
        self.root.resizable(False, False)

        form = self.root  # REQUIRED by CAT

        try:
            self.root.attributes("-topmost", True)
        except Exception:
            pass

        self.root.lift()

        Tk.Label(self.root, text="Set velocity of selected MIDI notes").pack(pady=(10, 5))

        btn_frame = Tk.Frame(self.root)
        btn_frame.pack(pady=10)

        Tk.Button(
            btn_frame,
            text="Ghost",
            width=12,
            command=lambda: apply_velocity(1)
        ).grid(row=0, column=0, padx=8)

        Tk.Button(
            btn_frame,
            text="Normal",
            width=12,
            command=lambda: apply_velocity(96)
        ).grid(row=0, column=1, padx=8)

        Tk.Button(
            btn_frame,
            text="Accent",
            width=12,
            command=lambda: apply_velocity(127)
        ).grid(row=0, column=2, padx=8)

        Tk.Button(
            self.root,
            text="Close",
            width=10,
            command=self.exit
        ).pack(pady=(0, 10))

        self._center_window(360, 130)

    def _center_window(self, width, height):
        self.root.update_idletasks()
        sw = self.root.winfo_screenwidth()
        sh = self.root.winfo_screenheight()
        x = int((sw - width) / 2)
        y = int((sh - height) / 2)
        self.root.geometry("{}x{}+{}+{}".format(width, height, x, y))

    # -------------------------------------------------
    # REQUIRED BY CAT
    # -------------------------------------------------

    def run(self):
        global running_mod
        w = self.root
        if running_mod:
            w = running_mod.form
        w.update()

    def alive(self):
        global running_mod
        w = self.root
        if running_mod:
            w = running_mod.form
        try:
            return w.winfo_exists()
        except Exception:
            return False

    def exit(self):
        try:
            self.root.destroy()
        except Exception:
            pass


# -------------------------------------------------
# LAUNCH (REQUIRED STRUCTURE)
# -------------------------------------------------

def launch():
    NoteSelectorUI()


if __name__ == '__main__':
    launch()