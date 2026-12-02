"""Main window of SMRIS AI Surveillance: logo + the tab view (Live Feed / Playback)."""

import customtkinter as ctk 
import numpy as np
from PIL import Image 
import cv2
from utils.constants import *
from UI.tab_view import TabView


class App (ctk.CTk):
    """Root CustomTkinter window."""

    def __init__ (self, app_name="SMRIS AI Surveillance"):
        super ().__init__ ()
        self.title (app_name)
        self._state_before_windows_set_titlebar_color = 'zoomed'  # CustomTkinter restores this state on Windows: opens maximized
        ui_scale = self.fit_to_screen ()
        self.minsize(int (1200 * ui_scale), int (800 * ui_scale))
        # self.bind('<Escape>', lambda e: self.quit()) 
        self.tabview = None

    def fit_to_screen (self):
        """Scale every widget, font and image down when the screen is smaller than DESIGN_SCREEN_SIZE.

        The layout was made for a 1920x1080 screen. Sizes are in CustomTkinter
        units, already multiplied by the Windows display scaling (e.g. 150 %),
        so the usable screen is its size in pixels divided by that factor.
        `wm_maxsize` is the usable area (without the taskbar) in pixels; it is used
        because `winfo_screenwidth` is already divided by the display scaling on
        some Tk versions and not on others.
        Returns the scale factor (1 on a large enough screen).
        """
        dpi_scaling = ctk.ScalingTracker.get_window_dpi_scaling (self)
        max_w, max_h = self.wm_maxsize ()
        screen_w = max_w / dpi_scaling
        screen_h = max_h / dpi_scaling
        ui_scale = min (1, screen_w / DESIGN_SCREEN_SIZE[0], screen_h / DESIGN_SCREEN_SIZE[1])
        ctk.set_widget_scaling (ui_scale)
        return ui_scale

    def run (self):
        """Build the UI, start the camera loop and block in the Tk main loop until the window is closed."""
        self.ui_setup ()
        self.tabview.open_camera ()
        self.mainloop ()
        self.cleanup ()

    def ui_setup (self):
        """Create the logo bar and the tab view (all the controls are in UI/tab_view.py)."""

        self.parent_frame = ctk.CTkFrame (self, fg_color='transparent')
        # self.parent_frame.pack (expand=True, fill='both', pady=20, padx = 60)
        self.parent_frame.place (relx=0.02, rely=0.05, relwidth=.96, relheight=.9)

        logo = cv2.cvtColor(cv2.imread ("UI/gfx/smris_surveillance_logo.png", -1), cv2.COLOR_BGR2RGBA) 
        logo = ctk.CTkImage (dark_image=Image.fromarray(logo), size=(np.array (logo.shape[:2][::-1]) * .4).tolist ())

        self.logo_frame = ctk.CTkFrame (self.parent_frame, fg_color='transparent')
        # self.logo_frame.pack (side='top', expand=False, fill='x', pady=0, ipady=0)
        self.logo_frame.place (x=0, y=0, relwidth=1, relheight=.05)
        self.logo_label = ctk.CTkLabel (self.logo_frame, text='', image=logo, fg_color='transparent', bg_color='transparent')
        self.logo_label.pack (side='left', expand=False, padx=0, pady=0, ipady=0)

        # tabview to navigate through tabs
        self.tabview = TabView(self.parent_frame, segmented_button_selected_color=VIOLET_LIGHT, segmented_button_selected_hover_color=VIOLET_LIGHT)
        # self.tabview.pack(expand=True, fill='both')
        self.tabview.place (relx=0, rely=.05, relwidth=1, relheight=.95)

        self.tabview._segmented_button.configure(font=('Calibri', 20), height = 40)

        
    def cleanup (self):
        """Release the camera when the window is closed."""
        self.tabview.input_vcap.release ()

