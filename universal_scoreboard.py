"""
Universal Scoreboard
Created by Ramun Flame
"""

VERSION = "16.2.1"

_GITHUB_REPO   = "ualkotob/universal-scoreboard"
_API_URL       = f"https://api.github.com/repos/{_GITHUB_REPO}/releases/latest"
_RELEASES_PAGE = f"https://github.com/{_GITHUB_REPO}/releases"

import sys
import json
import os
import time
import socket
import threading
import base64
import ctypes
import webbrowser
from datetime import datetime
try:
    import requests as _requests
    _requests_available = True
except ImportError:
    _requests_available = False
try:
    import gspread
    from google.oauth2.service_account import Credentials
    _gsheets_available = True
except ImportError:
    _gsheets_available = False
import colorsys
import random
import re
import traceback
from collections import deque
from copy import deepcopy
from pynput import keyboard
from PyQt6.QtWidgets import (QApplication, QWidget, QLabel, QVBoxLayout, 
                             QGridLayout, QFrame, QTextEdit, QDialog,
                             QComboBox, QPushButton, QHBoxLayout, QScrollArea,
                             QSizePolicy, QLineEdit, QFormLayout, QMessageBox,
                             QInputDialog, QCheckBox, QSlider, QToolTip,
                             QGraphicsOpacityEffect, QTableWidget, QTableWidgetItem,
                             QProgressDialog, QTreeWidget, QTreeWidgetItem,
                             QHeaderView, QMenu, QTabWidget,
                             QCompleter, QColorDialog, QToolButton)
from PyQt6.QtCore import Qt, QPoint, QTimer, pyqtSignal, QObject, QThread, QStringListModel, QModelIndex
from PyQt6.QtGui import QFont, QColor, QPalette, QPainter, QPen, QFontMetrics, QFontDatabase, QPainterPath, QBrush, QClipboard, QIcon, QPixmap
from PyQt6.QtGui import QTextLayout, QTextOption

os.chdir(os.path.dirname(os.path.abspath(sys.argv[0])))

# Embedded scoreboard icon (32x32 PNG, base64-encoded)
_SCOREBOARD_ICON_B64 = (
    "iVBORw0KGgoAAAANSUhEUgAAACAAAAAgCAYAAABzenr0AAAHL0lEQVR42p2XW2xVxxWGvzWz97GDjWoKhEskrAgUkaYlplAFmkaJEylKQxqMo77kpS+R2khRBCmXGiNRIbUp95e+VHmolLcgUu40AbUR7VOMDYZUBAptHLAoYFnicji292VWH2bf7FYN6ZaOzszes2etWetf/7+2MOVS1dZt23795PWbNx4xqmKt5X9dFgsW0jT1c2snjQFEJJ01a/Zwb++m8yLSqL4v+SAMQ958863XBgfPr3POdbROb30osAHGCKoKCsYYRASnDhHJNpDKLgr49flaVSWOY+r1+n1jzJlly767Z+/eXYeTJCkdUFV5/fWf9Hx59eovV7/6SrhmzWpmz541xU+tRAlEpsZi8ppy7v9v3Rrh4MHDHDt2fGLRooVb3n//97uSJPEOvP32+jUDA/0fbN68KezsfJYDBw5x9uwgSZIUp0C8YSNSbCtGkOzE+dg5H53ivSwVHR1P0tX1Kp98coodO3ZNLF/e8ePdu3cfCVS1pbPzxXe6u7vCF17oZN26DZwdHCQMwzx/kBnIAl4cXwRETPFcEDSLQp4aQXCqnD7dz6ef9vHuu7/i0qW/Nx09emy9qv7ZxjHLrl27trG39xe1LES0TGvBOSF1AmIBA1ikGJss136sYhAsiJl0DywqBmsMzc01hoeHsdayatXLHDhwcNbQ0D9PBqOjo4/OmNHW0tb2Dfr6+qjVasSp0j4vYM6sLOSqIBZjTBmVIsM+x/6ZoOr8XfH3xQg3RpThmwlhWKO//wzd3Wtoa5sx7caNkfbAGEJrraRpShTHxCk801Fj689aaZlmKsAKQIISfWLKR+rK+xlefJQUjHLvnmPrb+9w7lJKksSoKrVaKGBCoyqag0VEcA6eWRrS0mZQJ6gz4Cw4izrQFDSV7F+zn5T3XHUMmsD0bxpWdjyEUynLVwRrAzXVCjYiWCv0X3DEYyA1RUKFUCF0SOiQIEHCFAlSPw8dUnP+Xv7L12TPxurKmc9jrC3BC+BcRIApPVCgqWb469mItb9JeWRuAEpWVqbwPq/zvNxAC7JS8vV4wjLC8L+UK1cTwiDHT7lPYLCTqENEsAYu/CPhb1eSgtEEMNaCCJrVuhGDVJgSKRjCO+UUUKw1BBZfVZ74MvhYAufSgjDIDHl6TNA09WUlvqYdFhFQp6j3CKOCczqJGcMwLKrCv+CNClJUEqpASkBJL6gqThVxjqVLO5gzZ065sXii8aFVTAEmj/achBqNBufOfcb4xEQROUULZi4BbzDGegx4lvNAiKKIl156kS29PVNy/uDXqVN/YefOPSVXGEFUSEkr1eodMbgsGoARH56FCxf+38YBFi9eTK2pqTi5Os3yroUtUJxnFz8RATGGWq3GiRMnWbLk28yfN+9rmhbiOGb//g8ZazSwQeC1AIcxBkNZSX6eOVBquwfQ9evX2bhxM62tLT7vRiol5learNQ0w4U/mdf+e3fvFc2I5pHVklSrwQ0KQOZ5UcUGljRJuH37TmGQrHRMzgeSS7LBWpOpnsM5RxAGhUbk4MzVQ9WnwWVGg5zLNUOocw6NldbWVlqnT8+4ISeekmjyK4kTbt++jbU24xBbGMz31EykVbVMQfY/KQWIz+Hjjy+mp2cTM2fOnNLl/GfOkyTm8OGjfLBvv4+EiAddHusi7KboFahKnOcLyZhNSJKE5557lvb2BQ8MvdWrf8Tx4x9Rv3+frG8puSUDj0ilkakc2jgHzrlC3W1gOXfuPGNj4w/swNnBc9xvNApseJtaUb7cES1PX2IgrTblNDU1MzBwhrVrf878+fOK3q7a/1XFY3x8gosXL6LqyoYl04ccLzkNF2PxZWitJVA1U5pq30QODQ3xxRdD3nCheGVLLJMk3FZEq+wLveGsecnSkR9AVUmSRAJVxuI4dsYY09zcjHMOG9gCUMbaUkxy+a3wejHPC09LI4UOAE4hTVKampoQMURR5ERk3CxatODynTt37968eYunn/5+0YrnMXapK1rtqe1+oSFalmouaK6SghzyURSxcuUKRkdHqdfr99rbH71iNmzY8HkY1vr27dvPa91drFjxFI37DaI4JkkS0jQlTdNynKTEcUwURSRxQpL6eRxFRHFEHMck2Tx/J0kSxhoNln9vOd3dXez/8A8EQdC3ceO6C4GITPT2bt158uSffvDEE9+atm3bVo4d+yP9/QNEUTSJdMpuRieRSvV5FaQ5KMMwoKOjg1Wrfsjx4x/x8ccnxlc8tWKPiIxL/uXyxhs/fevy5Svbn3++c1p3dxdz5875CkWUryCpSR+83Lo1wqFDRzhx4uT4Y48t6n3vvd/tKT7Ncid6era8fPp0//o4jpe1tLa0BNYWpJ8zOxWazUuu2mgYazxmKDGTJin1er1eq9UGliz5zt7du3ccmfRxOsXb5u3b9ywZGbm5IEkS+3V7gf/2eQ64hx+e++WmTe98JiJj1Rf+Daw6v7n02sS1AAAAAElFTkSuQmCC"
)

def _find_scoreboard_icon_path():
    """Return the first existing scoreboard icon file in this script folder."""
    base_dir = os.path.dirname(os.path.abspath(sys.argv[0]))
    candidates = [
        "scoreboard_icon.ico",
        "scoreboard_icon.png",
        "scoreboard_icon.icns",
        "scoreboard_icon",
        "scoreboard.ico",
    ]
    for name in candidates:
        p = os.path.join(base_dir, name)
        if os.path.exists(p):
            return p
    return None

def _get_scoreboard_icon() -> QIcon:
    """Return scoreboard icon from embedded base64 payload."""
    try:
        icon_bytes = base64.b64decode(_SCOREBOARD_ICON_B64)
        pix = QPixmap()
        if pix.loadFromData(icon_bytes, "PNG"):
            return QIcon(pix)
    except Exception:
        pass

    return QIcon()

SCOREBOARD_GAP_SIZE = 10  # Base gap size in pixels between score and name columns (before scaling)
COMMAND_PORT = 5555       # TCP port for receiving IPC commands
DEFAULT_FONTS = ["Arial", "Calibri", "Consolas", "Courier New", "Lucida Console", "Meiryo UI", "Segoe UI", "Tahoma", "Times New Roman", "Verdana"]
HIGHLIGHT_FADE_DURATION = 0.25  # Duration in seconds for highlight fade in/out animations

# ========== SIGNAL FOR THREAD-SAFE COMMANDS ========== 
class CommandSignal(QObject):
    """Signal emitter for thread-safe command execution"""
    execute = pyqtSignal(str, object)

# ========== CUSTOM WIDGETS ==========
class OutlinedLabel(QLabel):
    """QLabel subclass that draws text with an outline"""
    def __init__(self, text="", parent=None):
        super().__init__(text, parent)
        self.outline_enabled = False
        self.outline_width = 2
        self.outline_color = QColor(0, 0, 0)  # Default black, will be updated
        self.parent_widget = parent
        # Disable clipping to allow outline to draw outside normal bounds
        self.setAttribute(Qt.WidgetAttribute.WA_OpaquePaintEvent, False)
    
    def set_outline(self, enabled, width=2, color=None):
        """Configure outline settings"""
        self.outline_enabled = enabled
        self.outline_width = width
        if color:
            self.outline_color = QColor(color) if isinstance(color, str) else color
        self.update()
    
    def sizeHint(self):
        """Override size hint to account for outline"""
        return super().sizeHint()
    
    def minimumSizeHint(self):
        """Override minimum size hint to account for outline"""
        return super().minimumSizeHint()
    
    def paintEvent(self, event):
        """Override paint to draw text with outline"""
        if not self.outline_enabled or not self.text():
            # Fall back to default painting
            super().paintEvent(event)
            return
        
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        painter.setRenderHint(QPainter.RenderHint.TextAntialiasing)
        
        # Get text and font
        text = self.text()
        font = self.font()
        painter.setFont(font)
        
        # Get scaled outline width
        scaled_width = self.outline_width
        if self.parent_widget:
            # Get scaling factor from parent
            scaling_factor = getattr(self.parent_widget, 'scaling_factor', 1.0)
            scaled_width = self.outline_width * scaling_factor
        
        # Create text path
        path = QPainterPath()
        rect = self.rect()
        
        # Get font metrics for proper baseline calculation
        metrics = QFontMetrics(font)
        
        # Account for outline padding (horizontal only) - use half the outline width
        outline_padding = int(scaled_width / 2)
        adjusted_rect = rect.adjusted(outline_padding, 0, -outline_padding, 0)
        
        # Calculate text position based on alignment
        alignment = self.alignment()
        lines = text.split('\n')
        line_spacing = metrics.lineSpacing()
        extra_height = (len(lines) - 1) * line_spacing
        ascent = metrics.ascent()

        # Calculate the first baseline for the full block.
        if alignment & Qt.AlignmentFlag.AlignBottom:
            y = adjusted_rect.bottom() - metrics.descent() - extra_height
        elif alignment & Qt.AlignmentFlag.AlignVCenter:
            y = rect.center().y() + ascent / 2 - metrics.descent() - extra_height / 2
        else:  # AlignTop
            y = adjusted_rect.top() + ascent

        for line in lines:
            if alignment & Qt.AlignmentFlag.AlignRight:
                x = adjusted_rect.right() - metrics.horizontalAdvance(line)
            elif alignment & Qt.AlignmentFlag.AlignHCenter:
                x = rect.center().x() - metrics.horizontalAdvance(line) / 2
            else:  # AlignLeft
                x = adjusted_rect.left()
            path.addText(float(x), float(y), font, line)
            y += line_spacing
        
        # Draw outline (stroke)
        pen = QPen(self.outline_color, scaled_width, Qt.PenStyle.SolidLine, Qt.PenCapStyle.RoundCap, Qt.PenJoinStyle.RoundJoin)
        painter.setPen(pen)
        painter.setBrush(Qt.BrushStyle.NoBrush)
        painter.drawPath(path)
        
        # Draw fill text
        # Try to get color from stylesheet first, fall back to palette
        style_sheet = self.styleSheet()
        text_color = self.palette().color(self.foregroundRole())
        
        # Parse color from stylesheet if present
        if 'color:' in style_sheet:
            try:
                match = re.search(r'color:\s*rgb\((\d+),\s*(\d+),\s*(\d+)\)', style_sheet)
                if match:
                    r, g, b = map(int, match.groups())
                    text_color = QColor(r, g, b)
            except:
                pass
        
        painter.setPen(Qt.PenStyle.NoPen)
        painter.setBrush(QBrush(text_color))
        painter.drawPath(path)


class StatusBadgeLabel(QLabel):
    """Short status label with an optional, reliably drawn diagonal strike."""
    def __init__(self, text="", crossed_out=False, parent=None):
        super().__init__(text, parent)
        self.crossed_out = bool(crossed_out)
        self.strike_color = QColor(255, 255, 255, 220)

    def set_strike_color(self, color):
        self.strike_color = color
        self.update()

    def paintEvent(self, event):
        super().paintEvent(event)
        if not self.crossed_out or not self.text():
            return
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        pen_width = max(2, round(self.height() * 0.09))
        painter.setPen(QPen(
            self.strike_color,
            pen_width,
            Qt.PenStyle.SolidLine,
            Qt.PenCapStyle.RoundCap,
        ))
        text_width = QFontMetrics(self.font()).horizontalAdvance(self.text())
        half_width = min(text_width * 0.58, self.width() * 0.46)
        center_x = self.width() / 2
        painter.drawLine(
            QPoint(round(center_x - half_width), round(self.height() * 0.80)),
            QPoint(round(center_x + half_width), round(self.height() * 0.20)),
        )


class OutlinedTextEdit(QTextEdit):
    """QTextEdit subclass that draws text with outlines using QPainter"""
    def __init__(self, parent=None):
        super().__init__(parent)
        self.outline_enabled = False
        self.outline_width = 2
        self.outline_color = QColor(0, 0, 0)
        self.parent_widget = parent
        self.base_text_color = QColor(255, 255, 255)
        self.setFrameStyle(0)  # Remove frame
        
    def set_outline(self, enabled, width=2, color=None):
        """Configure outline settings"""
        self.outline_enabled = enabled
        self.outline_width = width
        if color:
            self.outline_color = QColor(color) if isinstance(color, str) else color
        self.viewport().update()  # Force repaint
    
    def set_text_color(self, color):
        """Set the base text color"""
        self.base_text_color = QColor(color) if isinstance(color, str) else color
        self.viewport().update()  # Force repaint
    
    def paintEvent(self, event):
        """Override paint event to draw text with outlines"""
        if not self.outline_enabled or not self.toPlainText():
            # Use default painting if outline is disabled
            super().paintEvent(event)
            return
        
        # Get the viewport and create painter
        painter = QPainter(self.viewport())
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        painter.setRenderHint(QPainter.RenderHint.TextAntialiasing)
        
        # Get text and font
        text = self.toPlainText()
        font = self.font()
        painter.setFont(font)
        
        # Get scaled outline width
        scaled_width = self.outline_width
        if self.parent_widget:
            scaling_factor = getattr(self.parent_widget, 'scaling_factor', 1.0)
            scaled_width = int(self.outline_width * scaling_factor)
        
        # Get text metrics
        fm = QFontMetrics(font)
        
        # Draw each line of text
        lines = text.split('\n')
        y_offset = fm.ascent()
        
        for line in lines:
            if not line:
                y_offset += fm.height()
                continue
                
            # Create path for this line
            path = QPainterPath()
            path.addText(5, y_offset, font, line)
            
            # Draw outline (stroke)
            pen = QPen(self.outline_color, scaled_width, Qt.PenStyle.SolidLine, 
                      Qt.PenCapStyle.RoundCap, Qt.PenJoinStyle.RoundJoin)
            painter.setPen(pen)
            painter.setBrush(Qt.BrushStyle.NoBrush)
            painter.drawPath(path)
            
            # Draw fill text
            painter.setPen(Qt.PenStyle.NoPen)
            painter.setBrush(QBrush(self.base_text_color))
            painter.drawPath(path)
            
            y_offset += fm.height()


# ========== CONFIGURATION ==========
SCOREBOARD_DATA_DIR  = "scoreboard_data"
OFFLINE_SHEETS_DIR   = os.path.join(SCOREBOARD_DATA_DIR, "offline_sheets")
os.makedirs(OFFLINE_SHEETS_DIR, exist_ok=True)

CONFIG_PATH = os.path.join(SCOREBOARD_DATA_DIR, "scoreboard_config.json")
# Migrate config from old root location on first run
_old_cfg = "scoreboard_config.json"
if not os.path.exists(CONFIG_PATH) and os.path.exists(_old_cfg):
    import shutil
    shutil.move(_old_cfg, CONFIG_PATH)
    print(f"Migrated {_old_cfg} -> {CONFIG_PATH}")

default_config = {
    "default_settings": None,  # Will store user's custom defaults
    "skipped_update_tag": "",  # Tag the user said No to on startup check
    "spreadsheet": {
        "selected": {
            "title": "Local Offline Scoreboard",
            "id": "__offline__local_offline_score_board",
            "offline": True,
            "json_path": os.path.join(OFFLINE_SHEETS_DIR, "local_scoreboard.json"),
            "rules": "",
            "points_header": "PTs",
            "player_header": "PLAYER"
        },
        "options": [
            {
                "title": "Local Offline Scoreboard",
                "id": "__offline__local_offline_score_board",
                "offline": True,
                "json_path": os.path.join(OFFLINE_SHEETS_DIR, "local_scoreboard.json"),
                "rules": "",
                "points_header": "PTs",
                "player_header": "PLAYER"
            }
        ]
    },
    "style": {
        "default_scale": {"selected": 4},
        "default_transparency": {"selected": 0.8},
        "row_spacing": {"selected": 3},
        "column_spacing": {"selected": 10},
        "snap_to_grid": {"selected": True},
        "scoreboard_min_width": {"selected": 300},
        "align_gap": {"selected": True},
        "background_color": {"selected": "black", "options": ["black", "white"]},
        "text_color": {"selected": "white"},
        "text_bold": {"selected": False},
        "decimal_display": {"selected": False},
        "hide_zero_scores": {"selected": True},
        "score_popup_enabled": {"selected": "enabled"},
        "score_popup_size": {"selected": 100},
        "score_popup_move": {"selected": 10},
        "score_popup_time": {"selected": 500},
        "score_popup_margins": {"selected": [[15,85],[15,85]]},
        "score_popup_pt_text": {"selected": "PT"},
        "keep_on_screen": {"selected": True},
        "footer_notes_enabled": {"selected": False},
        "team_headers_enabled": {"selected": True},
        "no_team_enabled": {"selected": True},
        "team_totals_enabled": {"selected": True},
        "highlight_intensity": {"selected": 40},
        "highlight_time": {"selected": 20000},
        "highlight_player_colors": {"selected": False},
        "show_score_changes": {"selected": True},
        "outline_thickness": {"selected": 0},
        "font_options": {"options": DEFAULT_FONTS.copy(), "selected": "Arial"},
        "rules_font": {"selected": "Arial"},
        "rules_scale": {"selected": 100},
        "score_font": {"selected": "Consolas"},
        "score_scale": {"selected": 100},
        "center_headers": {"selected": False},
        "auto_format_rules": {"selected": True},
        "header_bold": {"selected": True},
        "header_underline": {"selected": True},
        "delta_buttons": {"selected": "-1,+1,+2,+3"},
        "delta_button_width": {"selected": 22},
        "delta_commit_delay": {"selected": 3000},
        "delta_delay_together": {"selected": True},
        "delta_auto_send": {"selected": True},
        "cp_show_toolbar": {"selected": True},
        "control_panel_on_top": {"selected": False},
        "archive_host_name": {"selected": ""},
        "score_column_width": {"selected": 40},
        "name_column_width": {"selected": 80},
        "control_panel_open": {"selected": False},
        "player_sort": {"selected": "points"},
        "control_panel_scale": {"selected": 110},
        "control_panel_width": {"selected": 400},
        "default_alignment": {
            "selected": "left",
            "position": {"x": 0, "y": 0}
        }
    }
}

# ========== GOOGLE SHEETS SETUP ==========
def _load_credentials_dict(data_dir):
    """Load Google service-account credentials from scoreboard_data/.
    Tries plain .json first, then falls back to base64-encoded .bin."""
    bin_path = os.path.join(data_dir, "scoreboard_credentials.bin")
    json_path = os.path.join(data_dir, "scoreboard_credentials.json")
    if os.path.exists(json_path):
        with open(json_path, "r", encoding="utf-8-sig") as _f:
            return json.load(_f)
    if os.path.exists(bin_path):
        with open(bin_path, "rb") as _f:
            return json.loads(base64.decodebytes(_f.read()))
    return None

client = None
_credentials_dict = _load_credentials_dict(SCOREBOARD_DATA_DIR)
if _gsheets_available and _credentials_dict is not None:
    try:
        _scopes = ["https://spreadsheets.google.com/feeds", "https://www.googleapis.com/auth/drive"]
        _creds = Credentials.from_service_account_info(_credentials_dict, scopes=_scopes)
        client = gspread.authorize(_creds)
    except Exception as _e:
        print(f"Warning: Failed to load Google Sheets credentials: {_e}")
elif not _gsheets_available:
    print("Note: gspread/google-auth not installed — Google Sheets support disabled.")
else:
    print("Note: No credentials file found — Google Sheets support disabled.")

# ========== HELPER FUNCTIONS ==========
# Screen dimensions will be initialized after QApplication is created
DISPLAY_SCREEN_WIDTH = 2560
DISPLAY_SCREEN_HEIGHT = 1440

def scl(num):
    modifier_w, modifier_h = DISPLAY_SCREEN_WIDTH / 2560, DISPLAY_SCREEN_HEIGHT / 1440
    modifier = min(modifier_w, modifier_h)
    return int(num*modifier)

def adjust_transparency(transparency):
    """Adjust transparency to avoid fully transparent windows"""
    if transparency <= 0.0:
        return 0.01
    elif transparency > 1.0:
        return 1.0
    return transparency

def color_name_to_rgb(color_name):
    """Convert color name or hex to RGB tuple"""
    # Handle hex colors
    if isinstance(color_name, str) and color_name.startswith('#'):
        try:
            color = QColor(color_name)
            if color.isValid():
                return (color.red(), color.green(), color.blue())
        except:
            pass
    
    # Try Qt's built-in color name parsing
    color = QColor(color_name)
    if color.isValid():
        return (color.red(), color.green(), color.blue())
    
    # Fallback to gray if color is invalid
    return (128, 128, 128)

def interpolate_color(color1_name, color2_name, factor=0.3):
    """Interpolate between two colors"""
    rgb1 = color_name_to_rgb(color1_name)
    rgb2 = color_name_to_rgb(color2_name)
    
    r = int(rgb1[0] + (rgb2[0] - rgb1[0]) * factor)
    g = int(rgb1[1] + (rgb2[1] - rgb1[1]) * factor)
    b = int(rgb1[2] + (rgb2[2] - rgb1[2]) * factor)
    
    return (r, g, b)

def format_fraction(value, decimal_display=False):
    """Format score with fractions or decimals"""
    try:
        num = float(value)
        whole = int(num)
        decimal_part = num - whole
        
        # If decimal_display is enabled, show decimal numbers instead of fractions
        if decimal_display:
            if decimal_part == 0:
                return str(round(num, 1))  # Show .0 for whole numbers
            else:
                return str(round(num, 2))
        
        # Original fraction display logic - map decimal parts to fraction characters
        fraction_map = {0.25: "¼", -0.25: "¼", 0.5: "½", -0.5: "½", 0.75: "¾", -0.75: "¾"}
        
        if decimal_part in fraction_map:
            new_string = ""
            if num < 0:
                new_string += "-"
            if whole != 0:
                new_string += str(abs(whole))
            new_string += fraction_map[decimal_part]
            return new_string
        elif decimal_part != 0:
            return str(round(num, 2))
        return str(int(num))
    except (ValueError, TypeError):
        return str(value)

def _wrap_text_line(text, font, width):
    """Wrap a line at word boundaries, splitting words that exceed the width."""
    layout = QTextLayout(text, font)
    options = QTextOption()
    options.setWrapMode(QTextOption.WrapMode.WrapAtWordBoundaryOrAnywhere)
    layout.setTextOption(options)

    # Qt reports offsets in UTF-16 code units, including for emoji.
    encoded = text.encode('utf-16-le')
    lines = []
    layout.beginLayout()
    while (line := layout.createLine()).isValid():
        line.setLineWidth(width)
        start = line.textStart() * 2
        end = start + line.textLength() * 2
        lines.append(encoded[start:end].decode('utf-16-le').rstrip())
    layout.endLayout()
    return '\n'.join(lines)

def get_contrasting_text_color(bg_rgb, player_name, contrasting=True):
    """Generate a contrasting colorful text color based on player name and background"""
    
    # Calculate background luminance
    r, g, b = bg_rgb
    bg_luminance = (0.299 * r + 0.587 * g + 0.114 * b) / 255
    
    # Generate text color from player name with different seed
    random.seed(player_name + "_text")
    hue = random.randint(0, 360)
    saturation = random.randint(85, 100)  # High saturation for vibrant colors
    # Choose brightness with more extreme difference from background
    if bg_luminance < 0.5:
        # Dark background - use very bright text
        value = random.randint(90, 100)
    else:
        # Light background - use very dark text
        value = random.randint(10, 25)
    r, g, b = colorsys.hsv_to_rgb(hue / 360.0, saturation / 100.0, value / 100.0)
    text_rgb = (int(r * 255), int(g * 255), int(b * 255))
    random.seed()  # Reset random seed

    def luminance(rgb):
        r, g, b = [x / 255.0 for x in rgb]
        return 0.299 * r + 0.587 * g + 0.114 * b

    def contrast_ratio(rgb1, rgb2):
        l1 = luminance(rgb1) + 0.05
        l2 = luminance(rgb2) + 0.05
        return max(l1, l2) / min(l1, l2)

    # If the text color is too close to the background, adjust brightness until contrast is met
    if contrasting:
        min_contrast = 1.3  # Lowered threshold to allow more vibrant colors
        if contrast_ratio(text_rgb, bg_rgb) < min_contrast:
            # Convert back to HSV to adjust brightness
            r_norm, g_norm, b_norm = text_rgb[0] / 255.0, text_rgb[1] / 255.0, text_rgb[2] / 255.0
            h, s, v = colorsys.rgb_to_hsv(r_norm, g_norm, b_norm)
            
            # Determine direction to adjust brightness
            if bg_luminance < 0.5:
                # Dark background - make text brighter
                step = 0.05
                while v < 1.0 and contrast_ratio(text_rgb, bg_rgb) < min_contrast:
                    v = min(1.0, v + step)
                    r, g, b = colorsys.hsv_to_rgb(h, s, v)
                    text_rgb = (int(r * 255), int(g * 255), int(b * 255))
            else:
                # Light background - make text darker
                step = 0.05
                while v > 0.0 and contrast_ratio(text_rgb, bg_rgb) < min_contrast:
                    v = max(0.0, v - step)
                    r, g, b = colorsys.hsv_to_rgb(h, s, v)
                    text_rgb = (int(r * 255), int(g * 255), int(b * 255))
            
            # If still not enough contrast after maxing out brightness, fall back to black or white
            if contrast_ratio(text_rgb, bg_rgb) < min_contrast:
                if contrast_ratio((255,255,255), bg_rgb) > contrast_ratio((0,0,0), bg_rgb):
                    return (255,255,255)
                else:
                    return (0,0,0)
    return text_rgb

def generate_player_color(player_name):
    """Generate a consistent RGB color tuple for a player based on their name hash"""
    
    random.seed(player_name)
    hue = random.randint(0, 360)
    saturation = random.randint(70, 100)
    value = random.randint(50, 80)
    r, g, b = colorsys.hsv_to_rgb(hue / 360.0, saturation / 100.0, value / 100.0)
    bg_rgb = (int(r * 255), int(g * 255), int(b * 255))
    random.seed()  # Reset random seed
    
    return bg_rgb

# ========== BACKGROUND SHEET FETCHER ==========
class SheetFetcher(QThread):
    """Background thread for fetching Google Sheets data"""
    dataFetched = pyqtSignal(list)
    
    def __init__(self, sheet, lock=None):
        super().__init__()
        self.sheet = sheet
        self.lock = lock
        self.running = True
    
    def run(self):
        if self.sheet:
            try:
                if self.lock:
                    with self.lock:
                        data = self.sheet.get_all_values()
                else:
                    data = self.sheet.get_all_values()
                if data:
                    self.dataFetched.emit(data)
            except Exception as e:
                print(f"Error fetching data: {e}")
    
    def stop(self):
        self.running = False

# ========== LOCAL OFFLINE SHEET CLASSES ==========

_LOCAL_SHEET_ID   = "__local__"
_LOCAL_JSON_PATH  = os.path.join(OFFLINE_SHEETS_DIR, "local_scoreboard.json")

class LocalScoreData:
    """Thread-safe JSON-backed store shared by all local sheet adapters."""

    def __init__(self, json_path=_LOCAL_JSON_PATH):
        self._path = json_path
        self._lock = threading.Lock()
        if not os.path.exists(self._path):
            self._write({"rules": "", "players": [], "player_colors": {}})

    def _read(self):
        try:
            with open(self._path, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception:
            return {"rules": "", "players": []}

    def _write(self, data):
        with open(self._path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, ensure_ascii=False)

    @property
    def lock(self):
        return self._lock


class LocalDataSheet:
    """
    Adapts LocalScoreData as the 'Data' worksheet.
    Row layout:  PLAYER (col 0/1-based 1)  |  POINTS (col 1/1-based 2)  |  TEAM (col 2/1-based 3)
    """

    def __init__(self, store: LocalScoreData):
        self._s = store

    def get_all_values(self):
        with self._s.lock:
            d = self._s._read()
            rows = [["PLAYER", "POINTS", "TEAM"]]
            for p in d.get("players", []):
                if p.get("name", "").strip():
                    rows.append([p["name"], str(p.get("score", 0)), p.get("team", "")])
            return rows

    def update_cell(self, row, col, value):
        """1-based row/col where row 2 = first non-empty player (same as get_all_values)."""
        filtered_idx = row - 2  # 0-based index in the non-empty player list
        with self._s.lock:
            d = self._s._read()
            players = d.get("players", [])
            count = 0
            for j, p in enumerate(players):
                if p.get("name", "").strip():
                    if count == filtered_idx:
                        if col == 1:
                            players[j]["name"] = str(value)
                        elif col == 2:
                            players[j]["score"] = float(value) if value != "" else 0.0
                        elif col == 3:
                            players[j]["team"] = str(value)
                        break
                    count += 1
            self._s._write(d)

    def append_row(self, values):
        name  = str(values[0]) if len(values) > 0 else ""
        score = float(values[1]) if len(values) > 1 and values[1] != "" else 0.0
        with self._s.lock:
            d = self._s._read()
            # Restore saved colors if this player has history
            name_lower = name.strip().lower()
            bg, text = "", ""
            for k, v in d.get("player_colors", {}).items():
                if k.strip().lower() == name_lower:
                    bg   = v.get("bg", "")
                    text = v.get("text", "")
                    break
            d.setdefault("players", []).append(
                {"name": name, "score": score, "team": "", "bg": bg, "text": text}
            )
            self._s._write(d)

    def delete_rows(self, row):
        """1-based row (row 1 = header, row 2 = first player)."""
        with self._s.lock:
            d = self._s._read()
            players = d.get("players", [])
            idx = row - 2
            if 0 <= idx < len(players):
                players.pop(idx)
            self._s._write(d)

    def batch_clear(self, ranges):
        """Mark player rows as cleared (name='', score=0) without removing them.
        Call _purge_empty_players() once when the full pass is done.
        Row numbers match the filtered output of get_all_values() (header=row1, first
        non-empty player=row2, etc.), NOT the raw JSON array position.
        Handles multiple ranges correctly by building the filtered→raw mapping once."""
        # Collect all filtered indices to clear
        filtered_indices = set()
        for range_str in ranges:
            m = re.match(r'[A-Z]+(\d+)', range_str)
            if m:
                filtered_indices.add(int(m.group(1)) - 2)  # 0-based in filtered list
        if not filtered_indices:
            return
        with self._s.lock:
            d = self._s._read()
            players = d.get("players", [])
            # Build filtered→raw index mapping from the current snapshot
            count = 0
            for j, p in enumerate(players):
                if p.get("name", "").strip():
                    if count in filtered_indices:
                        players[j]["name"] = ""
                        players[j]["score"] = 0
                    count += 1
            self._s._write(d)

    def _purge_empty_players(self):
        """Remove placeholder entries left by batch_clear from the JSON store."""
        with self._s.lock:
            d = self._s._read()
            d["players"] = [p for p in d.get("players", []) if p.get("name", "").strip()]
            self._s._write(d)

    def update(self, range_str, values):
        """No-op on the data sheet (colors live in LocalPlayerColorsSheet)."""
        pass


class LocalScoreBoardSheet:
    """
    Adapts LocalScoreData as the read-only 'ScoreBoard' worksheet consumed by
    SheetFetcher / on_data_fetched.
    Row 0 = rules row, Row 1 = header, Row 2+ = player data.
    Column order: POINTS | PLAYER | TEAM | BG COLOR | TEXT COLOR
    """

    def __init__(self, store: LocalScoreData, rules="", points_header="PTs", player_header="PLAYER"):
        self._s = store
        self._rules = rules
        self._ph = points_header
        self._nameh = player_header

    def get_all_values(self):
        with self._s.lock:
            d = self._s._read()
            rows = [
                [self._rules],
                [self._ph, self._nameh, "TEAM", "BG COLOR", "TEXT COLOR"],
            ]
            players = sorted(
                [p for p in d.get("players", []) if p.get("name", "").strip()],
                key=lambda p: float(p.get("score", 0) or 0),
                reverse=True,
            )
            for p in players:
                rows.append([
                    str(p.get("score", 0)),
                    p["name"],
                    p.get("team", ""),
                    p.get("bg", ""),
                    p.get("text", ""),
                ])
            return rows


class LocalPlayerColorsSheet:
    """
    Adapts LocalScoreData as the 'Player Colors' worksheet.
    Row layout:  Player Name | Background Color | Text Color
    """

    def __init__(self, store: LocalScoreData):
        self._s = store

    def get_all_values(self):
        with self._s.lock:
            d = self._s._read()
            rows = [["Player Name", "Background Color", "Text Color"]]
            for p in d.get("players", []):
                if p.get("name", "").strip():
                    rows.append([p["name"], p.get("bg", ""), p.get("text", "")])
            return rows

    def update(self, range_str, values):
        """Handle 'B{i}:C{i}' ranges written by write_player_color_to_sheet."""
        m = re.match(r'[A-Z]+(\d+)', range_str)
        if not m:
            return
        idx = int(m.group(1)) - 2  # row 1 = header
        with self._s.lock:
            d = self._s._read()
            players = d.get("players", [])
            if 0 <= idx < len(players) and values and values[0]:
                bg   = values[0][0] if len(values[0]) > 0 else ""
                text = values[0][1] if len(values[0]) > 1 else ""
                players[idx]["bg"]   = bg
                players[idx]["text"] = text
                # Persist in root-level dict so colors survive a player list clear
                name = players[idx]["name"]
                d.setdefault("player_colors", {})[name] = {"bg": bg, "text": text}
            self._s._write(d)

    def append_row(self, values):
        """Called when the player isn't found — update by name match instead."""
        name = str(values[0]) if len(values) > 0 else ""
        bg   = str(values[1]) if len(values) > 1 else ""
        text = str(values[2]) if len(values) > 2 else ""
        with self._s.lock:
            d = self._s._read()
            for p in d.get("players", []):
                if p["name"].strip().lower() == name.strip().lower():
                    p["bg"]   = bg
                    p["text"] = text
                    # Persist in root-level dict so colors survive a player list clear
                    d.setdefault("player_colors", {})[p["name"]] = {"bg": bg, "text": text}
                    self._s._write(d)
                    return
            self._s._write(d)


class LocalPastSessionsSheet:
    """
    Adapts LocalScoreData as the 'Past Sessions' worksheet.
    Row layout: Host | Start | End | Time | Points | Player
    Stored under the 'past_sessions' key in the JSON store.
    """

    def __init__(self, store: LocalScoreData):
        self._s = store

    def get_all_values(self):
        with self._s.lock:
            d = self._s._read()
            rows = [["HOST", "START", "END", "TIME", "POINTS", "PLAYER"]]
            rows.extend(d.get("past_sessions", []))
            return rows

    def append_row(self, values, **kwargs):
        with self._s.lock:
            d = self._s._read()
            d.setdefault("past_sessions", []).append([str(v) for v in values])
            self._s._write(d)

    def append_rows(self, rows, **kwargs):
        with self._s.lock:
            d = self._s._read()
            past = d.setdefault("past_sessions", [])
            for row in rows:
                past.append([str(v) for v in row])
            self._s._write(d)


# ========== MAIN SCOREBOARD CLASS ==========
class ScoreboardWindow(QWidget):
    _leaderboard_names_fetched = pyqtSignal(object, object)

    def log_score_change(self, player_name, old_score, new_score, delta, team=""):
        """Log score changes to a file for the main program to read (like the tkinter version)"""
        try:
            log_entry = {
                "timestamp": time.strftime("%Y-%m-%d %H:%M:%S"),
                "player": player_name,
                "old_score": old_score,
                "new_score": new_score,
                "delta": delta
            }
            team = str(team or "").strip()
            if team:
                log_entry["team"] = team
            with open(os.path.join(SCOREBOARD_DATA_DIR, "score_changes.json"), "a", encoding="utf-8") as f:
                f.write(json.dumps(log_entry) + "\n")
        except Exception as e:
            print(f"Error logging score change: {e}")

    def write_score_to_sheet(self, player_name, delta):
        """Apply a score delta for a player in the Data sheet (PLAYER col1, POINTS col2)."""
        if not self.data_sheet:
            print("write_score_to_sheet: Data sheet not connected")
            return
        with self._sheet_lock:
            try:
                # Fetch all values from the Data sheet (row 1 = header)
                rows = self._api_call_with_retry(self.data_sheet.get_all_values)
                # Find the player row by matching PLAYER column (col index 0)
                for i, row in enumerate(rows[1:], start=2):  # 1-based, skip header
                    if row and row[0].strip().lower() == player_name.strip().lower():
                        old_score = float(row[1]) if len(row) > 1 and row[1] else 0.0
                        new_score = old_score + delta
                        self._api_call_with_retry(self.data_sheet.update_cell, i, 2, new_score)  # col 2 = POINTS
                        print(f"Data sheet write: {player_name} {old_score} -> {new_score}")
                        return
                # Player not found — write into first blank row rather than appending past blank rows
                first_empty = None
                for i, row in enumerate(rows[1:], start=2):
                    if not row or not row[0].strip():
                        first_empty = i
                        break
                if first_empty is not None:
                    self._api_call_with_retry(self.data_sheet.update_cell, first_empty, 1, player_name)
                    self._api_call_with_retry(self.data_sheet.update_cell, first_empty, 2, delta)
                    print(f"Data sheet write (new player): {player_name} score={delta}")
                else:
                    self._api_call_with_retry(self.data_sheet.append_row, [player_name, delta])
                    print(f"Data sheet write (new player): {player_name} score={delta}")
            except Exception as e:
                self._notify_write_error(e, "write_score_to_sheet")

    def set_absolute_score_on_sheet(self, player_name, target_score):
        """Set a player's score to an exact value in the Data sheet."""
        if not self.data_sheet:
            print("set_absolute_score_on_sheet: Data sheet not connected")
            return
        with self._sheet_lock:
            try:
                rows = self._api_call_with_retry(self.data_sheet.get_all_values)
                for i, row in enumerate(rows[1:], start=2):
                    if row and row[0].strip().lower() == player_name.strip().lower():
                        old_score = float(row[1]) if len(row) > 1 and row[1] else 0.0
                        self._api_call_with_retry(self.data_sheet.update_cell, i, 2, target_score)
                        print(f"Data sheet set absolute: {player_name} {old_score} -> {target_score}")
                        return
                # Player not found – create with target score
                self._api_call_with_retry(self.data_sheet.append_row, [player_name, target_score])
                print(f"Data sheet set absolute (new player): {player_name} score={target_score}")
            except Exception as e:
                self._notify_write_error(e, "set_absolute_score_on_sheet")

    def remove_player_from_sheet(self, player_name):
        """Blank a player's row on the Data sheet (keeps the row, clears the cells)."""
        if not self.data_sheet:
            print("remove_player_from_sheet: Data sheet not connected")
            return
        with self._sheet_lock:
            try:
                rows = self._api_call_with_retry(self.data_sheet.get_all_values)
                for i, row in enumerate(rows[1:], start=2):
                    if row and row[0].strip().lower() == player_name.strip().lower():
                        self._api_call_with_retry(self.data_sheet.batch_clear, [f'A{i}:Z{i}'])
                        print(f"Data sheet blank: '{player_name}' (row {i})")
                        return
                print(f"remove_player_from_sheet: player '{player_name}' not found")
            except Exception as e:
                self._notify_write_error(e, "remove_player_from_sheet")

    def remove_all_players_from_sheet(self):
        """Blank all player rows on the Data sheet (keeps rows, clears cells)."""
        if not self.data_sheet:
            print("remove_all_players_from_sheet: Data sheet not connected")
            return
        history_path = self._offline_player_history_path()
        with self._sheet_lock:
            try:
                rows = self._api_call_with_retry(self.data_sheet.get_all_values)
                to_blank = [i for i, row in enumerate(rows[1:], start=2) if row and row[0].strip()]
                if to_blank:
                    self._api_call_with_retry(self.data_sheet.batch_clear, [f'A{i}:Z{i}' for i in to_blank])
                    if hasattr(self.data_sheet, '_purge_empty_players'):
                        self.data_sheet._purge_empty_players()
                    if history_path:
                        self._remember_offline_player_names(history_path, [rows[i - 1][0].strip() for i in to_blank])
                print(f"Data sheet: blanked {len(to_blank)} player(s)")
            except Exception as e:
                self._notify_write_error(e, "remove_all_players_from_sheet")

    def rename_player_on_sheet(self, old_name, new_name):
        """Rename a player in the Data sheet (updates PLAYER column)."""
        if not self.data_sheet:
            print("rename_player_on_sheet: Data sheet not connected")
            return
        with self._sheet_lock:
            try:
                rows = self._api_call_with_retry(self.data_sheet.get_all_values)
                for i, row in enumerate(rows[1:], start=2):
                    if row and row[0].strip().lower() == old_name.strip().lower():
                        self._api_call_with_retry(self.data_sheet.update_cell, i, 1, new_name)
                        print(f"Data sheet rename: '{old_name}' -> '{new_name}'")
                        return
                print(f"rename_player_on_sheet: player '{old_name}' not found")
            except Exception as e:
                self._notify_write_error(e, "rename_player_on_sheet")

    def _write_scores_file(self):
        """Write current scores to a JSON file for the web server to read."""
        try:
            players = []
            if self.cached_data and len(self.cached_data) > 2:
                # Export the TEAM column whenever the sheet actually has one.
                # The has_teams display flag flips off when no player has a
                # team yet; gating the export on it blanked team data and
                # forced consumers to re-read the spreadsheet themselves.
                _hdr = [str(h or '').strip().upper() for h in (self.cached_data[1] or [])]
                _team_idx = _hdr.index("TEAM") if "TEAM" in _hdr else (2 if self.has_teams else -1)
                for row in self.cached_data[2:]:
                    if len(row) >= 2 and row[1]:
                        try:
                            score = float(row[0]) if row[0] != "" else 0.0
                        except (ValueError, TypeError):
                            score = 0.0
                        team = str(row[_team_idx]).strip() if (_team_idx >= 0 and len(row) > _team_idx) else ""
                        players.append({"name": str(row[1]), "score": score, "team": team})
            delta_buttons = self.config['style'].get('delta_buttons', {}).get('selected', '-1,+1,+2,+3')
            payload = {"players": players, "delta_buttons": delta_buttons}
            if self._player_names_revision is not None:
                payload['player_names_revision'] = self._player_names_revision

            if self._player_names_snapshot_pending:
                self._player_names_snapshot_pending = False
                names = list(dict.fromkeys(self._pm_cached_leaderboard_names + [p['name'] for p in players]))
                self._pm_cached_leaderboard_names = names
                if self.active_player_manager is not None:
                    self.active_player_manager._name_completer_model.setStringList(names)

            path = os.path.join(SCOREBOARD_DATA_DIR, 'scoreboard_scores.json')
            with open(path, 'w', encoding='utf-8') as f:
                json.dump(payload, f, ensure_ascii=False)
        except Exception as e:
            print(f"Error writing scores file: {e}")

    def _colors_for_export(self):
        """Return player_colors merged with generated fallbacks for any active player without saved colors."""
        export = dict(self.player_colors)
        if self.cached_data and len(self.cached_data) > 1:
            for row in self.cached_data[2:]:
                name = row[1].strip() if len(row) > 1 else ""
                if name and name not in export:
                    bg_rgb = generate_player_color(name)
                    bg_hex = '#{:02x}{:02x}{:02x}'.format(*bg_rgb)
                    text_rgb = get_contrasting_text_color(bg_rgb, name)
                    text_hex = '#{:02x}{:02x}{:02x}'.format(*text_rgb)
                    export[name] = {"bg": bg_hex, "text": text_hex}
        return export

    def _load_all_player_colors(self):
        """Load every row from the Player Colors sheet into self.player_colors and write the shared file."""
        if not self.player_colors_sheet:
            return
        try:
            with self._sheet_lock:
                rows = self.player_colors_sheet.get_all_values()
            if not rows or len(rows) < 2:
                return
            for row in rows[1:]:  # skip header row
                if not row or not row[0].strip():
                    continue
                name = row[0].strip()
                bg   = row[1].strip() if len(row) > 1 else ""
                text = row[2].strip() if len(row) > 2 else ""
                if bg or text:
                    self.player_colors[name] = {"bg": bg, "text": text}
            # Write out the full color map for the web server
            try:
                with open(os.path.join(SCOREBOARD_DATA_DIR, 'scoreboard_colors.json'), 'w', encoding='utf-8') as _cf:
                    json.dump(self._colors_for_export(), _cf, ensure_ascii=False)
            except Exception:
                pass
            print(f"Player Colors loaded: {len(self.player_colors)} entries.")
        except Exception as e:
            print(f"Error loading all player colors: {e}")

    def write_player_color_to_sheet(self, player_name, bg_color, text_color):
        """Write or update a player's bg/text colors in the 'Player Colors' sheet."""
        if not self.player_colors_sheet:
            print("write_player_color_to_sheet: Player Colors sheet not connected")
            return
        with self._sheet_lock:
            try:
                rows = self._api_call_with_retry(self.player_colors_sheet.get_all_values)
                for i, row in enumerate(rows[1:], start=2):
                    if row and row[0].strip().lower() == player_name.strip().lower():
                        self._api_call_with_retry(self.player_colors_sheet.update, f"B{i}:C{i}", [[bg_color, text_color]])
                        print(f"Player Colors updated: '{player_name}' bg={bg_color!r} text={text_color!r}")
                        return
                # Not found — fill a blank-name row first, otherwise append new row
                for i, row in enumerate(rows[1:], start=2):
                    if not row or not row[0].strip():
                        self._api_call_with_retry(self.player_colors_sheet.update, f"A{i}:C{i}", [[player_name, bg_color, text_color]])
                        print(f"Player Colors filled blank row: '{player_name}' bg={bg_color!r} text={text_color!r}")
                        return
                self._api_call_with_retry(self.player_colors_sheet.append_row, [player_name, bg_color, text_color])
                print(f"Player Colors new entry: '{player_name}' bg={bg_color!r} text={text_color!r}")
            except Exception as e:
                self._notify_write_error(e, "write_player_color_to_sheet")

    def set_team_on_sheet(self, player_name, team_name):
        """Set or clear a player's team in the Data sheet (TEAM column)."""
        if not self.data_sheet:
            print("set_team_on_sheet: Data sheet not connected")
            return
        with self._sheet_lock:
            try:
                rows = self._api_call_with_retry(self.data_sheet.get_all_values)
                if not rows:
                    return
                headers = [h.upper() for h in rows[0]]
                # Find PLAYER and TEAM column indices (1-based for update_cell)
                player_col = headers.index("PLAYER") if "PLAYER" in headers else 0
                if "TEAM" not in headers:
                    print("set_team_on_sheet: No TEAM column found in Data sheet")
                    return
                team_col = headers.index("TEAM")
                for i, row in enumerate(rows[1:], start=2):
                    row_player = row[player_col].strip() if len(row) > player_col else ""
                    if row_player.lower() == player_name.strip().lower():
                        self._api_call_with_retry(self.data_sheet.update_cell, i, team_col + 1, team_name)
                        print(f"Team set: '{player_name}' -> '{team_name}'")
                        return
                print(f"set_team_on_sheet: player '{player_name}' not found")
            except Exception as e:
                self._notify_write_error(e, "set_team_on_sheet")

    def _get_session_times_from_score_changes(self, player_names=None):
        """Infer session start/end from score_changes.json timestamps."""
        log_path = os.path.join(SCOREBOARD_DATA_DIR, "score_changes.json")
        if not os.path.exists(log_path):
            now = datetime.now()
            return now, now

        name_filter = None
        if player_names:
            name_filter = {str(n).strip().lower() for n in player_names if str(n).strip()}

        timestamps = []
        try:
            with open(log_path, "r", encoding="utf-8") as f:
                for line in f:
                    line = line.strip()
                    if not line:
                        continue
                    try:
                        entry = json.loads(line)
                    except Exception:
                        continue

                    player = str(entry.get("player", "")).strip().lower()
                    if name_filter is not None and player not in name_filter:
                        continue

                    ts_raw = str(entry.get("timestamp", "")).strip()
                    if not ts_raw:
                        continue

                    parsed = None
                    try:
                        parsed = datetime.strptime(ts_raw, "%Y-%m-%d %H:%M:%S")
                    except Exception:
                        try:
                            parsed = datetime.fromisoformat(ts_raw)
                        except Exception:
                            parsed = None
                    if parsed:
                        timestamps.append(parsed)
        except Exception as e:
            print(f"_get_session_times_from_score_changes error: {e}")

        if not timestamps:
            now = datetime.now()
            return now, now
        return min(timestamps), max(timestamps)

    def _sort_past_sessions_sheet(self):
        """Sort Past Sessions: newest session first, then highest points."""
        if not self.past_sessions_sheet:
            return
        # Local/offline adapter won't support spreadsheet batch_update.
        if not hasattr(self.past_sessions_sheet, "spreadsheet"):
            return
        try:
            start_col = 1
            points_col = 4
            try:
                hdr_rows = self.past_sessions_sheet.get_all_values()
                headers = [str(h).strip().upper() for h in (hdr_rows[0] if hdr_rows else [])]
                has_host = any(h == "HOST" for h in headers)
                if not has_host:
                    start_col = 0
                    points_col = 3
            except Exception:
                pass

            self.past_sessions_sheet.spreadsheet.batch_update({
                "requests": [{
                    "sortRange": {
                        "range": {
                            "sheetId": self.past_sessions_sheet.id,
                            "startRowIndex": 1,
                            "startColumnIndex": 0,
                            "endColumnIndex": 6,
                        },
                        "sortSpecs": [
                            {"dimensionIndex": start_col, "sortOrder": "DESCENDING"},
                            {"dimensionIndex": points_col, "sortOrder": "DESCENDING"},
                        ],
                    }
                }]
            })
        except Exception as e:
            print(f"Past Sessions sort skipped: {e}")

    def archive_current_session(self, host_name=""):
        """
        Archive Data sheet rows to Past Sessions using score_changes timestamps
        for start/end, then clear Data rows.
        """
        if not self.data_sheet:
            print("archive_current_session: Data sheet not connected")
            return False
        if not self.past_sessions_sheet:
            print("archive_current_session: 'Past Sessions' worksheet not found")
            return False

        host_name = (host_name or "").strip() or "Unknown"
        history_path = self._offline_player_history_path()

        with self._sheet_lock:
            try:
                rows = self._api_call_with_retry(self.data_sheet.get_all_values)
            except Exception as e:
                self._notify_write_error(e, "archive_current_session get Data")
                return False

            if not rows or len(rows) < 2:
                print("archive_current_session: Data sheet has no player rows")
                return False

            headers = [str(h).strip().upper() for h in rows[0]]
            player_col = headers.index("PLAYER") if "PLAYER" in headers else 0
            points_col = headers.index("POINTS") if "POINTS" in headers else (1 if len(headers) > 1 else 0)
            hide_zero_scores = bool(self.config.get('style', {}).get('hide_zero_scores', {}).get('selected', True))

            filtered = []
            rows_to_clear = []
            for i, row in enumerate(rows[1:], start=2):
                player = str(row[player_col]).strip() if len(row) > player_col else ""
                if not player:
                    continue
                try:
                    points = float(row[points_col]) if len(row) > points_col and row[points_col] != "" else 0.0
                except Exception:
                    points = 0.0
                if hide_zero_scores and points == 0:
                    continue
                filtered.append((player, points))
                rows_to_clear.append(i)

            if not filtered:
                print("archive_current_session: No player rows to archive (based on hide zero toggle)")
                return False

            start_time, end_time = self._get_session_times_from_score_changes([p for p, _ in filtered])
            duration_seconds = max(0.0, (end_time - start_time).total_seconds())
            duration_days = duration_seconds / (60 * 60 * 24)

            # USER_ENTERED will parse these as datetime/time values in Google Sheets.
            start_value = start_time.strftime("%Y-%m-%d %H:%M:%S")
            end_value = end_time.strftime("%Y-%m-%d %H:%M:%S")
            time_value = duration_days

            # Support both Past Sessions layouts:
            # - With Host column: Host | Start | End | Time/Total | Points | Player
            # - Without Host column: Start | End | Time/Total | Points | Player
            has_host_col = True
            try:
                past_rows = self.past_sessions_sheet.get_all_values()
                past_headers = [str(h).strip().upper() for h in (past_rows[0] if past_rows else [])]
                if past_headers:
                    has_host_col = any(h == "HOST" for h in past_headers)
            except Exception:
                pass

            if has_host_col:
                rows_to_append = [
                    [host_name, start_value, end_value, time_value, points, player]
                    for player, points in filtered
                ]
            else:
                rows_to_append = [
                    [start_value, end_value, time_value, points, player]
                    for player, points in filtered
                ]

            try:
                if hasattr(self.past_sessions_sheet, "append_rows"):
                    try:
                        self._api_call_with_retry(self.past_sessions_sheet.append_rows, rows_to_append, value_input_option="USER_ENTERED")
                    except TypeError:
                        self._api_call_with_retry(self.past_sessions_sheet.append_rows, rows_to_append)
                else:
                    for row_data in rows_to_append:
                        try:
                            self._api_call_with_retry(self.past_sessions_sheet.append_row, row_data, value_input_option="USER_ENTERED")
                        except TypeError:
                            self._api_call_with_retry(self.past_sessions_sheet.append_row, row_data)
            except Exception as e:
                self._notify_write_error(e, "archive_current_session append")
                return False

            try:
                self._api_call_with_retry(self.data_sheet.batch_clear, [f"A{r}:Z{r}" for r in rows_to_clear])
                # For local offline stores: remove placeholder rows left by batch_clear
                if hasattr(self.data_sheet, '_purge_empty_players'):
                    self.data_sheet._purge_empty_players()
            except Exception as e:
                self._notify_write_error(e, "archive_current_session clear Data")
                return False

            self._sort_past_sessions_sheet()

            # Session archived; clear score change history for the next session window.
            try:
                open(os.path.join(SCOREBOARD_DATA_DIR, "score_changes.json"), "w", encoding="utf-8").close()
            except Exception as e:
                print(f"archive_current_session: could not clear score_changes.json: {e}")

            if history_path:
                self._remember_offline_player_names(history_path, [player for player, _ in filtered])

        print(f"Archived {len(rows_to_append)} row(s) to Past Sessions for host '{host_name}'.")
        return True

    def _offline_player_history_path(self):
        selected = self.config.get("spreadsheet", {}).get("selected", {})
        if selected.get("offline"):
            return selected.get("json_path", _LOCAL_JSON_PATH).replace(".json", "_history.json")
        return None

    @staticmethod
    def _remember_offline_player_names(path, names):
        try:
            existing = _read_offline_player_names(path)
            merged = list(dict.fromkeys(existing + names))
            if merged != existing:
                with open(path, "w", encoding="utf-8") as f:
                    json.dump(merged, f, indent=2, ensure_ascii=False)
        except (OSError, ValueError) as e:
            print(f"Error saving offline player history: {e}")

    def refresh_leaderboard_names(self):
        """Refresh autocomplete history without opening the control panel."""
        source = self.sheet
        leaderboard = self.leaderboard_sheet
        history_path = self._offline_player_history_path()
        if source is None or (history_path is None and isinstance(source, LocalScoreBoardSheet)):
            return
        if source is self._leaderboard_fetching:
            return
        self._leaderboard_fetching = source

        def fetch_names():
            names = None
            try:
                with self._sheet_lock:
                    if leaderboard is not None:
                        rows = leaderboard.get_all_values()
                        header = [h.strip().upper() for h in rows[0]] if rows else []
                        col = header.index("PLAYER") if "PLAYER" in header else 0
                        names = [row[col].strip() for row in rows[1:] if len(row) > col and row[col].strip()]
                    else:
                        names = _read_offline_player_names(history_path) if history_path else []
            except Exception as e:
                print(f"Error refreshing player autocomplete: {e}")
            self._leaderboard_names_fetched.emit(source, names)

        threading.Thread(target=fetch_names, daemon=True).start()

    def _on_leaderboard_names_fetched(self, source, names):
        if source is not self._leaderboard_fetching:
            return
        self._leaderboard_fetching = None
        if source is not self.sheet:
            return
        if names is not None:
            self._pm_cached_leaderboard_names = names
            self._player_names_snapshot_pending = True
            if _write_leaderboard_names_file(names):
                self._player_names_revision = time.time_ns()

    def _write_team_names_file(self):
        """Fetch team names from the Teams sheet and write to scoreboard_teams.json."""
        try:
            ts = self.teams_sheet
            names = []
            if ts:
                rows = ts.get_all_values()
                if rows:
                    header = [h.strip().upper() for h in rows[0]]
                    col = header.index("TEAM") if "TEAM" in header else 0
                    names = [row[col].strip() for row in rows[1:] if len(row) > col and row[col].strip()]
            path = os.path.join(SCOREBOARD_DATA_DIR, "scoreboard_teams.json")
            with open(path, 'w', encoding='utf-8') as f:
                json.dump(names, f, ensure_ascii=False)
        except Exception as e:
            print(f"_write_team_names_file error: {e}")

    def _api_call_with_retry(self, func, *args, max_retries=3):
        """Execute a sheet API call with exponential backoff on transient errors."""
        for attempt in range(max_retries + 1):
            try:
                result = func(*args)
                # Reset error counter on any successful API call
                self._consecutive_sheet_errors = 0
                return result
            except Exception as e:
                err_str = str(e).lower()
                is_transient = any(x in err_str for x in [
                    '429', 'quota', 'rate', '500', '503', '502', 'timeout', 'connection'
                ])
                if is_transient and attempt < max_retries:
                    wait_time = (2 ** attempt) + random.uniform(0, 1)
                    print(f"Sheet API transient error (attempt {attempt + 1}/{max_retries}): {e}. Retrying in {wait_time:.1f}s...")
                    time.sleep(wait_time)
                else:
                    raise

    def _try_reconnect_sheet(self):
        """Attempt to reconnect to the sheet after persistent write errors."""
        print("Attempting sheet reconnect after persistent errors...")
        self._reconnect_scheduled = False
        self._consecutive_sheet_errors = 0
        self.connect_sheet()

    def _notify_write_error(self, e, context=""):
        print(f"{context + ': ' if context else ''}Error: {e}")
        self._consecutive_sheet_errors += 1
        if self._consecutive_sheet_errors >= 3 and not self._reconnect_scheduled:
            print(f"Sheet write errors hit {self._consecutive_sheet_errors} consecutive failures — scheduling reconnect...")
            self._reconnect_scheduled = True
            QTimer.singleShot(2000, self._try_reconnect_sheet)

    def __init__(self):
        super().__init__()

        # Command signal for thread-safe execution
        self.command_signal = CommandSignal()
        self.command_signal.execute.connect(self.execute_command)
        self._leaderboard_names_fetched.connect(self._on_leaderboard_names_fetched)
        
        # Load configuration
        self.load_config()
        
        # Initialize state
        self.cached_data = []
        self.previous_scores = {}
        self.changed_players = set()
        self.score_deltas = {}
        self.score_deltas_raw = {}  # Running numeric total while highlight is active
        self.change_timestamps = {}  # Track when highlights were added
        self.drag_position = QPoint()
        self.dragging = False
        
        # Score animation state
        self.animated_scores = {}  # Current displayed scores (may be animating)
        self.target_scores = {}  # Target scores to animate towards
        self.score_animation_timer = QTimer()
        self.score_animation_timer.timeout.connect(self.update_score_animations)
        self.score_animation_timer.start(50)  # Update animations every 50ms
        
        # Highlight fade animation state
        self.highlight_fade_alpha = {}  # Current fade alpha for each player (0.0 to 1.0)
        self.highlight_fade_target = {}  # Target fade alpha (0.0 = faded out, 1.0 = fully visible)
        self.highlight_fade_timer = QTimer()
        self.highlight_fade_timer.timeout.connect(self.update_highlight_fades)
        self.highlight_fade_timer.start(50)  # Update fades every 50ms
        
        # Highlight timeout checker (separate from polling for responsiveness)
        self.highlight_timeout_timer = QTimer()
        self.highlight_timeout_timer.timeout.connect(self.check_highlight_timeouts)
        self.highlight_timeout_timer.start(100)  # Check timeouts every 100ms
        self.extended_stats = False
        self.extended_stats_widths = {}  # Store calculated column widths for extended stats
        self.end_toggle = False
        self.snap_to_grid_enabled = self.config['style'].get('snap_to_grid', {}).get('selected', True)
        self.player_colors = {}
        self.has_teams = False
        self.hide_scoreboard = False
        self.active_popups = []  # Track active score popup windows
        self.active_settings_dialog = None  # Track active settings dialog
        self.active_player_manager = None   # Track active player manager dialog
        # Shared autocomplete cache for PlayerManagerDialog instances.
        # Prevents re-fetch/log spam when the control panel is closed/reopened.
        self._pm_cached_leaderboard_names = []
        self._pm_cached_team_names = []
        self._player_names_snapshot_pending = True
        self._player_names_revision = None
        self._leaderboard_fetching = None
        self._app_closing = False              # Set True during full app shutdown to suppress close-event side-effects
        self.global_shortcuts_enabled = False  # Start disabled
        self.last_cached_rules = None  # Track last rules from sheet to preserve manual overrides
        self.sizing_for_end_stats = False  # Flag to skip position adjustments during end stats sizing
        self.initial_load = True  # Flag to skip highlights/popups on first load
        self.extended_stats_saved_position = None  # Save position before extended stats causes resize
        self._sheet_lock = threading.Lock()  # Serialize all Data sheet read-modify-write operations
        self._consecutive_sheet_errors = 0   # Count consecutive sheet write failures
        self._reconnect_scheduled = False       # Whether a reconnect is already queued
        self.submitted_names: set = set()  # Player names that have submitted a web answer this round
        self.buzz_order: dict = {}             # Player name -> buzz rank (1-based) for buzzer rounds
        self.served_names: set = set()      # Player names who were served the current question (show ?)
        self.skip_granted_name: str = ''    # Player name currently granted a skip (show >>?)
        self.player_badges: dict = {}       # name -> key -> {text, priority}
        self.buzzer_locked_names: set = set()  # Player names whose web buzzers are disabled
        self._emoji_popups: list = []       # Active floating emoji animations
        self._emoji_pending = deque()       # Pending emoji events waiting to spawn
        self._emoji_last_accept = {}        # Per-player last accepted timestamp (anti-spam)
        # Emoji anti-spam / backlog limits
        self._emoji_min_interval = 0.12     # Seconds between accepted emoji per player
        self._emoji_pending_max = 60        # Max queued pending events
        self._emoji_pending_ttl = 1.75      # Drop pending events older than this (seconds)
        self._emoji_active_max = 48         # Max concurrent visible emoji popups
        self._emoji_spawn_per_tick = 3      # Max pending -> active promotions per frame
        self._emoji_timer = QTimer()
        self._emoji_timer.timeout.connect(self._tick_emoji_popups)
        self._emoji_timer.start(33)  # ~30 fps
        
        # Scaling
        self.scaling_levels = [0.6, 0.7, 0.8, 0.9, 1.0, 1.1, 1.2, 1.3, 1.4, 1.5, 1.6, 1.7, 1.8, 1.9, 2.0, 2.1, 2.2, 2.3, 2.4, 2.5, 2.6, 2.7, 2.8, 2.9, 3.0]
        self.current_scale_index = self.config['style']['default_scale']['selected']
        self.scaling_factor = self.scaling_levels[self.current_scale_index]
        
        # Connect to Google Sheets
        self.sheet = None
        self.data_sheet = None
        self.leaderboard_sheet = None
        self.player_colors_sheet = None
        self.teams_sheet = None
        self.past_sessions_sheet = None
        self.connect_sheet()
        
        # Setup UI
        self.init_ui()
        
        # Start update timer
        self.update_timer = QTimer()
        self.update_timer.timeout.connect(self.start_fetch)
        self.update_timer.start(3000)  # Update every 3 seconds

        # Background fetcher
        self.fetcher = None
        
        # Initial load
        self.start_fetch()
        
        # Apply initial alignment after a brief delay to ensure window is sized
        QTimer.singleShot(100, self.apply_initial_alignment)
        
        # Keep window on top - raise it periodically
        self.stay_on_top_timer = QTimer()
        self.stay_on_top_timer.timeout.connect(self.ensure_on_top)
        self.stay_on_top_timer.start(500)  # Check every 500ms
    
    def ensure_on_top(self):
        """Ensure window stays on top"""
        self.raise_()
    
    def apply_initial_alignment(self):
        """Apply the configured alignment on startup"""
        alignment = self.config['style']['default_alignment']['selected']
        if alignment == "left":
            self.align_left()
        elif alignment == "right":
            self.align_right()
        elif alignment == "current":
            # Use saved position
            pos = self.config['style']['default_alignment'].get('position', {'x': 0, 'y': 0})
            self.move(pos['x'], pos['y'])
        
    def load_config(self):
        """Load configuration from file and clamp scale index if needed. Always add missing keys from default_config."""
        def merge_defaults(cfg, defaults):
            for k, v in defaults.items():
                if k not in cfg:
                    cfg[k] = deepcopy(v)
                elif isinstance(v, dict) and isinstance(cfg[k], dict):
                    merge_defaults(cfg[k], v)
        if os.path.exists(CONFIG_PATH):
            with open(CONFIG_PATH, "r", encoding="utf-8") as f:
                self.config = json.load(f)
            # Preserve the saved selected entry before merging — the default selected
            # is an offline sheet and merge_defaults would inject "offline": True into
            # any Google Sheet entry that doesn't already have that key.
            _saved_selected = self.config.get("spreadsheet", {}).get("selected")
            merge_defaults(self.config, default_config)
            if _saved_selected is not None:
                self.config["spreadsheet"]["selected"] = _saved_selected
            # Save config to persist any newly added default keys
            with open(CONFIG_PATH, "w", encoding="utf-8") as f:
                json.dump(self.config, f, indent=4)
        else:
            self.config = deepcopy(default_config)
            with open(CONFIG_PATH, "w", encoding="utf-8") as f:
                json.dump(self.config, f, indent=4)

        # Migrate any old __local__ entries to the new offline option format
        _needs_save = False
        for _opt in self.config.get("spreadsheet", {}).get("options", []):
            if _opt.get("id") == _LOCAL_SHEET_ID:
                _opt["id"]             = "__offline__local_offline_score_board"
                _opt["offline"]        = True
                _opt.setdefault("json_path",      os.path.join(OFFLINE_SHEETS_DIR, "local_scoreboard.json"))
                _opt.setdefault("rules",          "")
                _opt.setdefault("points_header",  "POINTS")
                _opt.setdefault("player_header",  "PLAYER")
                _needs_save = True
        # Also migrate the selected option if it was the old local sentinel
        sel = self.config.get("spreadsheet", {}).get("selected", {})
        if sel.get("id") == _LOCAL_SHEET_ID:
            sel["id"]             = "__offline__local_offline_score_board"
            sel["offline"]        = True
            sel.setdefault("json_path",      os.path.join(OFFLINE_SHEETS_DIR, "local_scoreboard.json"))
            sel.setdefault("rules",          "")
            sel.setdefault("points_header",  "POINTS")
            sel.setdefault("player_header",  "PLAYER")
            _needs_save = True
        if _needs_save:
            with open(CONFIG_PATH, "w", encoding="utf-8") as f:
                json.dump(self.config, f, indent=4)

        # Strip offline-related keys that were incorrectly injected by merge_defaults
        # into real Google Sheet entries (those whose id doesn't start with "__offline__").
        _offline_keys = {"offline", "json_path", "rules", "points_header", "player_header"}
        _sheet_cfg = self.config.get("spreadsheet", {})
        _entries_to_clean = [_sheet_cfg.get("selected", {})] + _sheet_cfg.get("options", [])
        _clean_needed = False
        for _entry in _entries_to_clean:
            _eid = _entry.get("id", "")
            if not str(_eid).startswith("__offline__") and _eid != _LOCAL_SHEET_ID:
                for _k in _offline_keys:
                    if _k in _entry:
                        del _entry[_k]
                        _clean_needed = True
        if _clean_needed:
            with open(CONFIG_PATH, "w", encoding="utf-8") as f:
                json.dump(self.config, f, indent=4)

        # Clamp default_scale.selected to valid range for scaling_levels
        scaling_levels = [0.6, 0.7, 0.8, 0.9, 1.0, 1.1, 1.2, 1.3, 1.4, 1.5, 1.6, 1.7, 1.8, 1.9, 2.0, 2.1, 2.2, 2.3, 2.4, 2.5, 2.6, 2.7, 2.8, 2.9, 3.0]
        scale_selected = self.config['style']['default_scale'].get('selected', 4)
        if not isinstance(scale_selected, int):
            scale_selected = 4
        max_index = len(scaling_levels) - 1
        if scale_selected < 0:
            scale_selected = 0
        elif scale_selected > max_index:
            scale_selected = max_index
        self.config['style']['default_scale']['selected'] = scale_selected
    
    def save_config(self):
        """Save configuration to file"""
        with open(CONFIG_PATH, "w", encoding="utf-8") as f:
            json.dump(self.config, f, indent=4)
    
    def connect_sheet(self):
        """Connect to Google Sheets (or local file if local mode selected)."""
        selected = self.config["spreadsheet"]["selected"]
        if selected.get("offline", False) or selected.get("id") == _LOCAL_SHEET_ID:
            self._connect_local()
            return
        sheet_id = selected["id"]
        if client is None:
            # Attempt a fresh credential load in case module-level load failed
            # (e.g. working directory not yet set at import time)
            _loaded_client = None
            if _gsheets_available:
                try:
                    _cd = _load_credentials_dict(SCOREBOARD_DATA_DIR)
                    if _cd is not None:
                        _sc = ["https://spreadsheets.google.com/feeds", "https://www.googleapis.com/auth/drive"]
                        _loaded_client = gspread.authorize(Credentials.from_service_account_info(_cd, scopes=_sc))
                except Exception as _e:
                    print(f"Warning: Could not load Google Sheets credentials: {_e}")
            if _loaded_client is None:
                print("No Google Sheets credentials available. Falling back to offline mode.")
                self._connect_local()
                return
        else:
            _loaded_client = client
        try:
            spreadsheet = _loaded_client.open_by_url(f"https://docs.google.com/spreadsheets/d/{sheet_id}")
            self.sheet = spreadsheet.worksheet("ScoreBoard")
            try:
                self.data_sheet = spreadsheet.worksheet("Data")
            except Exception:
                self.data_sheet = None
                print("Warning: 'Data' worksheet not found — score writes disabled.")
            try:
                self.leaderboard_sheet = spreadsheet.worksheet("Leaderboard")
            except Exception:
                self.leaderboard_sheet = None
                print("Warning: 'Leaderboard' worksheet not found — using the current roster for name autocomplete.")
            try:
                self.player_colors_sheet = spreadsheet.worksheet("Player Colors")
            except Exception:
                self.player_colors_sheet = None
                print("Warning: 'Player Colors' worksheet not found — color editing disabled.")
            try:
                self.teams_sheet = spreadsheet.worksheet("Teams")
            except Exception:
                self.teams_sheet = None
                print("Warning: 'Teams' worksheet not found — using teams from the current roster for autocomplete.")
            try:
                self.past_sessions_sheet = spreadsheet.worksheet("Past Sessions")
            except Exception:
                self.past_sessions_sheet = None
                print("Warning: 'Past Sessions' worksheet not found — archive button disabled.")
            print(f"Connected to: {self.config['spreadsheet']['selected']['title']}")
            # Reset initial load flag and clear previous scores when changing sheets
            self.initial_load = True
            self.previous_scores = {}
            self.changed_players.clear()
            self.score_deltas.clear()
            self.animated_scores.clear()
            self.target_scores.clear()
            self.highlight_fade_alpha.clear()
            self.highlight_fade_target.clear()
            # Sheet source changed: reset shared control-panel autocomplete caches.
            self._pm_cached_leaderboard_names = []
            self._pm_cached_team_names = []
            self._player_names_snapshot_pending = True
            # Load full player color history in background
            threading.Thread(target=self._load_all_player_colors, daemon=True).start()
        except Exception as e:
            print(f"Error connecting to sheet: {e}")
            self.sheet = None
            self.leaderboard_sheet = None
            self.player_colors_sheet = None
            self.teams_sheet = None
            self.data_sheet = None
            self.past_sessions_sheet = None
        # Refresh autocomplete lists in the control panel if it's open
        if self.active_player_manager:
            try:
                self.active_player_manager.reload_autocomplete()
            except RuntimeError:
                pass
        self.refresh_leaderboard_names()

    def _connect_local(self):
        """Switch to local offline mode backed by a per-sheet JSON file."""
        opt = self.config["spreadsheet"]["selected"]
        json_path      = opt.get("json_path", _LOCAL_JSON_PATH)
        rules          = opt.get("rules", "")
        points_header  = opt.get("points_header", "POINTS")
        player_header  = opt.get("player_header", "PLAYER")
        store = LocalScoreData(json_path)
        # Purge any stale empty player entries left by interrupted operations
        LocalDataSheet(store)._purge_empty_players()
        self.sheet               = LocalScoreBoardSheet(store, rules, points_header, player_header)
        self.data_sheet          = LocalDataSheet(store)
        self.player_colors_sheet = LocalPlayerColorsSheet(store)
        self.past_sessions_sheet = LocalPastSessionsSheet(store)
        self.leaderboard_sheet   = None
        self.teams_sheet         = None
        self.initial_load        = True
        self.previous_scores     = {}
        self.changed_players.clear()
        self.score_deltas.clear()
        self.animated_scores.clear()
        self.target_scores.clear()
        self.highlight_fade_alpha.clear()
        self.highlight_fade_target.clear()
        # Data source changed: reset shared control-panel autocomplete caches.
        self._pm_cached_leaderboard_names = []
        self._pm_cached_team_names = []
        self._player_names_snapshot_pending = True
        print(f"Local offline mode: reading/writing {json_path}")
        # Load full player color history in background
        threading.Thread(target=self._load_all_player_colors, daemon=True).start()
        # Refresh autocomplete lists in the control panel if it's open
        if self.active_player_manager:
            try:
                self.active_player_manager.reload_autocomplete()
            except RuntimeError:
                pass
        self.refresh_leaderboard_names()

    def init_ui(self):
        """Initialize the user interface"""
        # Set window title (shows in taskbar)
        self.setWindowTitle("Scoreboard")
        
        # Window flags
        self.setWindowFlags(
            Qt.WindowType.FramelessWindowHint | 
            Qt.WindowType.WindowStaysOnTopHint |
            Qt.WindowType.Tool
        )
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)
        
        # Set maximum size to 3x screen dimensions to allow very large scaling
        screen = QApplication.primaryScreen().geometry()
        self.setMaximumSize(screen.width() * 3, screen.height() * 3)
        
        # Main layout
        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)
        
        # Background frame
        self.background_frame = QFrame()
        self.update_background_style()
        
        # Content layout
        self.content_layout = QVBoxLayout()
        self.content_layout.setContentsMargins(5, 5, 5, 5)
        self.content_layout.setSpacing(0)
        self.background_frame.setLayout(self.content_layout)
        
        # Rules section (will be populated in redraw)
        self.rules_title = OutlinedLabel()
        self.rules_title.setTextInteractionFlags(Qt.TextInteractionFlag.NoTextInteraction)  # Disable text selection
        self.content_layout.addWidget(self.rules_title)
        
        # Rules text container (will hold OutlinedLabel widgets for each line)
        self.rules_text_container = QWidget()
        self.rules_text_layout = QVBoxLayout()
        self.rules_text_layout.setContentsMargins(0, 0, 0, 0)
        self.rules_text_layout.setSpacing(0)
        self.rules_text_container.setLayout(self.rules_text_layout)
        self.rules_text_container.setStyleSheet("background-color: transparent;")
        self.content_layout.addWidget(self.rules_text_container)
        self.rules_labels = []  # Store labels for outline updates
        
        # Separator
        self.separator = QFrame()
        self.separator.setFrameShape(QFrame.Shape.HLine)
        self.update_separator_style()
        self.separator.hide()  # Hidden by default
        self.content_layout.addWidget(self.separator)
        self.content_layout.addSpacing(5)
        
        # Score grid
        self.score_grid = QGridLayout()
        column_spacing = self.config['style'].get('column_spacing', {}).get('selected', 10)
        self.score_grid.setHorizontalSpacing(int(column_spacing * self.scaling_factor))  # Horizontal spacing between columns
        row_spacing = self.config['style'].get('row_spacing', {}).get('selected', 3)
        self.score_grid.setVerticalSpacing(row_spacing)  # Vertical spacing between rows
        self.score_grid.setColumnStretch(0, 0)  # Score column doesn't stretch
        self.score_grid.setColumnStretch(1, 1)  # Name column stretches
        self.score_labels = []
        self.content_layout.addLayout(self.score_grid)
        
        # Footer notes (optional)
        self.footer_widget = OutlinedTextEdit(self)
        score_scale = self.config['style'].get('score_scale', {}).get('selected', 100) / 100.0
        footer_font = QFont(self.config['style']['score_font']['selected'], max(8, int(10 * self.scaling_factor * score_scale)))
        self.footer_widget.setFont(footer_font)
        self.footer_widget.setStyleSheet(self.get_footer_text_style())
        text_color = self.config['style']['text_color']['selected']
        self.footer_widget.set_text_color(text_color)
        self.footer_widget.setMinimumHeight(1)
        self.footer_widget.setMinimumWidth(10)
        self.footer_widget.setMaximumHeight(24)
        self.footer_widget.setMaximumWidth(20000)
        # Remove maximum size constraints so it can expand with the window
        self.footer_widget.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)
        self.footer_widget.setVerticalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        self.footer_widget.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        self.footer_widget.setFocusPolicy(Qt.FocusPolicy.ClickFocus)  # Only focus when clicked
        # Auto-resize height based on content
        self.footer_widget.textChanged.connect(self._adjust_footer_height)
        self.content_layout.addWidget(self.footer_widget)
        
        # Show/hide based on config
        if self.config['style']['footer_notes_enabled']['selected']:
            self.footer_widget.show()
        else:
            self.footer_widget.hide()
        
        # Add stretch at bottom
        self.content_layout.addStretch()
        
        main_layout.addWidget(self.background_frame)
        self.setLayout(main_layout)
        
        # Set size policy to allow content-based sizing
        self.setMinimumSize(200, 60)
        
        # Position window at top-left
        self.move(0, 0)
    
    def update_background_style(self):
        """Update background frame style"""
        bg_color = color_name_to_rgb(self.config['style']['background_color']['selected'])
        transparency = adjust_transparency(self.config['style']['default_transparency']['selected'])

        alpha = int(transparency * 255)
        
        self.background_frame.setStyleSheet(f"""
            QFrame {{
                background-color: rgba({bg_color[0]}, {bg_color[1]}, {bg_color[2]}, {alpha});
                border: none;
            }}
        """)
    
    def update_separator_style(self):
        """Update separator style"""
        text_color = color_name_to_rgb(self.config['style']['text_color']['selected'])
        self.separator.setStyleSheet(f"""
            background-color: rgb({text_color[0]}, {text_color[1]}, {text_color[2]});
            min-height: 2px;
            max-height: 2px;
        """)
    
    def get_text_style(self, bold=False, underline=False):
        """Get text stylesheet"""
        text_color = color_name_to_rgb(self.config['style']['text_color']['selected'])
        
        # Note: Qt stylesheets don't support text-shadow, so outlines only work on OutlinedLabel widgets
        style = f"""
            color: rgb({text_color[0]}, {text_color[1]}, {text_color[2]});
            background-color: transparent;
        """
        if underline:
            style += "text-decoration: underline;"
        return style
    
    def get_footer_text_style(self):
        """Get text stylesheet for footer with outline support"""
        text_color = color_name_to_rgb(self.config['style']['text_color']['selected'])
        outline_thickness = self.config['style'].get('outline_thickness', {}).get('selected', 0)
        bg_color = self.config['style']['background_color']['selected']
        
        style = f"""
            color: rgb({text_color[0]}, {text_color[1]}, {text_color[2]});
            background-color: transparent;
        """
        
        # Add text-stroke for outline effect (works in QTextEdit with HTML rendering)
        if outline_thickness > 0:
            bg_rgb = color_name_to_rgb(bg_color)
            scaled_width = int(outline_thickness * self.scaling_factor)
            # Use border on the widget since text-shadow isn't supported in Qt stylesheets
            # We'll handle this via HTML formatting instead
            pass
        
        return style
    
    def get_text_color_hex(self):
        """Get text color as hex string for HTML"""
        text_color = color_name_to_rgb(self.config['style']['text_color']['selected'])
        return f"#{text_color[0]:02x}{text_color[1]:02x}{text_color[2]:02x}"
    
    def update_label_outlines(self):
        """Update outline settings for all OutlinedLabel widgets"""
        outline_thickness = self.config['style'].get('outline_thickness', {}).get('selected', 0)
        bg_color = self.config['style']['background_color']['selected']
        outline_width = int(outline_thickness * self.scaling_factor)
        text_outline = outline_thickness > 0
        
        # Update rules title
        if hasattr(self, 'rules_title') and isinstance(self.rules_title, OutlinedLabel):
            self.rules_title.set_outline(text_outline, width=outline_width, color=bg_color)
        
        # Update rules text labels
        if hasattr(self, 'rules_labels'):
            for label in self.rules_labels:
                if isinstance(label, OutlinedLabel):
                    label.set_outline(text_outline, width=outline_width, color=bg_color)
        
        # Update footer widget
        if hasattr(self, 'footer_widget') and isinstance(self.footer_widget, OutlinedTextEdit):
            self.footer_widget.set_outline(text_outline, width=outline_thickness, color=bg_color)
        
        # Update all score labels
        if hasattr(self, 'score_labels'):
            for label in self.score_labels:
                if isinstance(label, OutlinedLabel):
                    # Check if this label has a custom outline color stored
                    if hasattr(label, 'custom_outline_color'):
                        label.set_outline(text_outline, width=outline_width, color=label.custom_outline_color)
                    else:
                        label.set_outline(text_outline, width=outline_width, color=bg_color)
                # For QWidget containers, update child labels
                elif isinstance(label, QWidget):
                    for child in label.findChildren(OutlinedLabel):
                        # Check if this label has a custom outline color stored
                        if hasattr(child, 'custom_outline_color'):
                            child.set_outline(text_outline, width=outline_width, color=child.custom_outline_color)
                        else:
                            child.set_outline(text_outline, width=outline_width, color=bg_color)
    
    def start_fetch(self):
        """Start fetching data in background thread"""
        if not self.sheet:
            return
        
        # Don't start a new fetch if one is already running
        if self.fetcher and self.fetcher.isRunning():
            return

        self._apply_pending_color_commands()

        # Pass the sheet lock to the fetcher so reads and writes are serialized
        # through the same lock — preventing concurrent access to the gspread HTTP session.
        is_offline = self.config["spreadsheet"]["selected"].get("offline", False)
        self.fetcher = SheetFetcher(self.sheet, self._sheet_lock if not is_offline else None)
        self.fetcher.dataFetched.connect(self.on_data_fetched)
        self.fetcher.start()

    def _apply_pending_color_commands(self):
        """Apply any color-change commands written by the web server."""
        f_path = os.path.join(SCOREBOARD_DATA_DIR, 'scoreboard_color_commands.json')
        if not os.path.exists(f_path):
            return
        try:
            with open(f_path, 'r', encoding='utf-8') as _f:
                commands = json.load(_f)
            if not commands:
                return
            os.remove(f_path)
            for cmd in commands:
                name = str(cmd.get('name', '')).strip()
                bg   = str(cmd.get('bg',   '')).strip()
                text = str(cmd.get('text', '')).strip()
                if name:
                    threading.Thread(
                        target=self.write_player_color_to_sheet,
                        args=(name, bg, text),
                        daemon=True,
                    ).start()
        except Exception as e:
            print(f"[color cmd] apply error: {e}")

    def _find_player_row_widget(self, name):
        """Return the row_widget for a given player name, or None."""
        for widget in self.score_labels:
            if hasattr(widget, 'player_name') and widget.player_name == name:
                return widget
        return None

    def _spawn_emoji_popup(self, name, emoji):
        """Create an emoji label that slides left-to-right across the player's row."""
        row = self._find_player_row_widget(name)
        if row is None:
            return
        try:
            if not row.isVisible():
                return
            row_top = row.mapTo(self, QPoint(0, 0))
            row_left = row_top.x()
            row_right = row_left + row.width()
            row_mid_y = row_top.y() + row.height() // 2
            font_size = max(14, int(22 * self.scaling_factor))
            lbl = QLabel(emoji, self)
            lbl.setFont(QFont('Segoe UI Emoji', font_size))
            lbl.setAttribute(Qt.WidgetAttribute.WA_TransparentForMouseEvents)
            lbl.setStyleSheet('background: transparent;')
            lbl.adjustSize()
            # Start just off the left edge; travel to just past the right edge
            x_start = float(row_left - lbl.width())
            x_end   = float(row_right)
            # Random vertical jitter so multiple emojis don't all share the same line
            jitter = random.randint(-max(1, row.height() // 4), max(1, row.height() // 4))
            y = float(row_mid_y - lbl.height() // 2 + jitter)
            lbl.move(int(x_start), int(y))
            effect = QGraphicsOpacityEffect(lbl)
            effect.setOpacity(0.0)
            lbl.setGraphicsEffect(effect)
            lbl.show()
            lbl.raise_()
            # age-based: 8 fade-in | hold | 10 fade-out frames over 55 total (~1.8s)
            self._emoji_popups.append({
                'label': lbl, 'effect': effect,
                'x': x_start, 'y': y,
                'x_start': x_start, 'x_end': x_end,
                'age': 0, 'total': 55, 'fade_in': 8, 'fade_out': 10,
            })
        except Exception:
            pass

    def _enqueue_emoji_popup(self, name, emoji):
        """Queue an emoji popup with anti-spam and backlog controls."""
        if not name or not emoji:
            return
        now = time.time()

        # Per-player cooldown: ignore excessively fast repeats.
        last = self._emoji_last_accept.get(name, 0.0)
        if now - last < self._emoji_min_interval:
            return
        self._emoji_last_accept[name] = now

        # Bound pending queue so it can't grow unbounded under spam/autoclickers.
        if len(self._emoji_pending) >= self._emoji_pending_max:
            # Keep newest intent; drop oldest pending first.
            self._emoji_pending.popleft()
        self._emoji_pending.append((now, name, emoji))

    def _tick_emoji_popups(self):
        """Advance all floating emoji animations (called ~30fps)."""
        now = time.time()

        # Drop stale pending emoji so delayed playback doesn't continue long after spam stops.
        while self._emoji_pending and (now - self._emoji_pending[0][0]) > self._emoji_pending_ttl:
            self._emoji_pending.popleft()

        # Promote pending -> active with bounded throughput and active count.
        promoted = 0
        while (
            self._emoji_pending
            and len(self._emoji_popups) < self._emoji_active_max
            and promoted < self._emoji_spawn_per_tick
        ):
            _ts, name, emoji = self._emoji_pending.popleft()
            self._spawn_emoji_popup(name, emoji)
            promoted += 1

        if not self._emoji_popups:
            return

        still_active = []
        for popup in self._emoji_popups:
            popup['age'] += 1
            age, total = popup['age'], popup['total']
            fi, fo = popup['fade_in'], popup['fade_out']
            # Slide x linearly from x_start to x_end over the full lifetime
            t = age / total
            popup['x'] = popup['x_start'] + t * (popup['x_end'] - popup['x_start'])
            if age <= fi:
                opacity = age / fi
            elif age >= total - fo:
                opacity = max(0.0, (total - age) / fo)
            else:
                opacity = 1.0
            try:
                lbl = popup['label']
                popup['effect'].setOpacity(opacity)
                lbl.move(int(popup['x']), int(popup['y']))
                if age < total:
                    still_active.append(popup)
                else:
                    lbl.deleteLater()
            except RuntimeError:
                pass
        self._emoji_popups = still_active

    def check_highlight_timeouts(self):
        """Check if any highlights should start fading out or be removed (runs every 100ms)"""
        # Clear highlights after configured time (start fade out before removal)
        highlight_duration_ms = self.config['style'].get('highlight_time', {}).get('selected', 20000)
        highlight_duration_s = highlight_duration_ms / 1000.0
        fade_duration_s = HIGHLIGHT_FADE_DURATION
        
        # Ensure minimum total time for fade in + fade out
        if highlight_duration_s < fade_duration_s:
            # For very short durations, start fade out immediately after fade in completes
            fade_start_time = fade_duration_s
        else:
            # Normal case: start fade out before removal
            fade_start_time = highlight_duration_s - fade_duration_s
        
        current_time = time.time()
        players_to_remove = []
        for player in list(self.changed_players):
            time_elapsed = current_time - self.change_timestamps.get(player, 0)
            
            # Check if we should start fading out
            current_target = self.highlight_fade_target.get(player, 1.0)
            if current_target > 0.5 and time_elapsed >= fade_start_time:
                # Start fading out (only if not already fading out)
                self.highlight_fade_target[player] = 0.0
            
            # Only remove from changed_players after fade completes (check if alpha is close to 0)
            removal_time = fade_start_time + fade_duration_s
            if time_elapsed >= removal_time and self.highlight_fade_alpha.get(player, 1.0) < 0.1:
                players_to_remove.append(player)
        
        for player in players_to_remove:
            self.changed_players.discard(player)
            self.score_deltas.pop(player, None)
            self.score_deltas_raw.pop(player, None)
            self.change_timestamps.pop(player, None)
            self.highlight_fade_alpha.pop(player, None)
            self.highlight_fade_target.pop(player, None)
    
    def on_data_fetched(self, data):
        """Process fetched data on main thread"""
        if not data:
            return
        fetcher = self.sender()
        if isinstance(fetcher, SheetFetcher) and fetcher.sheet is not self.sheet:
            return
        
        # Extract player colors from the data (BG COLOR / TEXT COLOR header columns)
        if data and len(data) > 1:
            # Find color column indices from the header row (data[1]) by looking
            # for "COLOR" in the header name — same rule used by excluded_cols.
            # This avoids the positional row[-2]/row[-1] bug where extra columns
            # in the rules row (data[0]) pad all rows and shift the positions.
            header_row = data[1] if len(data) > 1 else []
            color_cols = [i for i, h in enumerate(header_row) if h and "COLOR" in h.upper()]
            bg_color_col = color_cols[0] if len(color_cols) >= 1 else None
            text_color_col = color_cols[1] if len(color_cols) >= 2 else None
            if bg_color_col is not None or text_color_col is not None:
                for row in data[2:]:  # Skip header rows
                    name = row[1] if len(row) > 1 else ""
                    if name:
                        bg_color = row[bg_color_col] if bg_color_col is not None and bg_color_col < len(row) and row[bg_color_col] else ""
                        text_color = row[text_color_col] if text_color_col is not None and text_color_col < len(row) and row[text_color_col] else ""
                        if bg_color or text_color:
                            self.player_colors[name] = {"bg": bg_color, "text": text_color}
        
        # Check for changes
        if len(data) > 1:
            _score_headers = [str(h or '').strip().upper() for h in (data[1] or [])]
            _score_team_idx = _score_headers.index("TEAM") if "TEAM" in _score_headers else -1
            for row in data[2:]:  # Skip header rows
                if len(row) >= 2:
                    player_name = row[1]
                    player_team = (
                        str(row[_score_team_idx] or '').strip()
                        if _score_team_idx >= 0 and len(row) > _score_team_idx
                        else ""
                    )
                    try:
                        current_score = float(row[0])
                        if player_name in self.previous_scores:
                            old_score = self.previous_scores[player_name]
                            if current_score != old_score:
                                delta = current_score - old_score
                                self.changed_players.add(player_name)
                                decimal_display = self.config['style']['decimal_display']['selected']
                                # Accumulate delta if highlight is still active, otherwise start fresh
                                if player_name in self.score_deltas_raw:
                                    self.score_deltas_raw[player_name] += delta
                                else:
                                    self.score_deltas_raw[player_name] = delta
                                self.score_deltas[player_name] = format_fraction(self.score_deltas_raw[player_name], decimal_display)
                                self.change_timestamps[player_name] = time.time()
                                # Log score change
                                self.log_score_change(
                                    player_name, old_score, current_score, delta,
                                    player_team,
                                )
                                # Show score popup with just this change (not accumulated)
                                popup_setting = self.config['style']['score_popup_enabled']['selected']
                                if not self.initial_load and popup_setting != False:
                                    self.show_score_popup(player_name, format_fraction(delta, decimal_display))
                                
                                # Start fade in animation for highlight (skip on initial load)
                                # Only restart fade-in if not already highlighted
                                if not self.initial_load:
                                    if player_name not in self.changed_players or self.highlight_fade_alpha.get(player_name, 0.0) < 0.1:
                                        self.highlight_fade_alpha[player_name] = 0.0
                                    self.highlight_fade_target[player_name] = 1.0
                                else:
                                    self.highlight_fade_alpha[player_name] = 1.0
                                    self.highlight_fade_target[player_name] = 1.0
                                
                                # Set up score animation (skip on initial load for instant display)
                                if self.initial_load:
                                    self.animated_scores[player_name] = current_score
                                    self.target_scores[player_name] = current_score
                                else:
                                    if player_name not in self.animated_scores:
                                        self.animated_scores[player_name] = old_score
                                    self.target_scores[player_name] = current_score
                        else:
                            # New player - treat as score change from 0 if score is not 0 (but not on initial load)
                            if not self.initial_load and current_score != 0:
                                self.changed_players.add(player_name)
                                decimal_display = self.config['style']['decimal_display']['selected']
                                self.score_deltas_raw[player_name] = current_score
                                self.score_deltas[player_name] = format_fraction(current_score, decimal_display)
                                self.change_timestamps[player_name] = time.time()
                                # Log score change (from 0)
                                self.log_score_change(
                                    player_name, 0, current_score, current_score,
                                    player_team,
                                )
                                # Show score popup if enabled
                                popup_setting = self.config['style']['score_popup_enabled']['selected']
                                if popup_setting != False:
                                    self.show_score_popup(player_name, format_fraction(current_score, decimal_display))
                                
                                # Start fade in animation for highlight
                                self.highlight_fade_alpha[player_name] = 0.0
                                self.highlight_fade_target[player_name] = 1.0
                                
                                # Set up score animation from 0 (not on initial load)
                                self.animated_scores[player_name] = 0
                                self.target_scores[player_name] = current_score
                            else:
                                # Initial load or zero score - no animation
                                self.animated_scores[player_name] = current_score
                                self.target_scores[player_name] = current_score
                        
                        self.previous_scores[player_name] = current_score
                    except (ValueError, IndexError):
                        pass
            
            # Remove state for players no longer present in the sheet.
            # previous_scores must be cleared so re-added players start fresh.
            current_players = {row[1] for row in data[2:] if len(row) >= 2 and row[1]}
            for gone in list(self.previous_scores.keys()):
                if gone not in current_players:
                    self.previous_scores.pop(gone, None)
                    self.score_deltas_raw.pop(gone, None)

            # Clear initial load flag after first data fetch
            if self.initial_load:
                self.initial_load = False
        
        sheet_rules = data[0][0] if data[0] else ""
        if not self.cached_data or sheet_rules != self.last_cached_rules:
            self.last_cached_rules = sheet_rules
            self.cached_data = data
        else:
            # Preserve manually edited rules while refreshing the player rows.
            self.cached_data[1:] = data[1:]
        
        # Only redraw if not currently dragging
        if not self.dragging:
            self.redraw_window()
        # Write player colors to shared file for web server
        try:
            with open(os.path.join(SCOREBOARD_DATA_DIR, 'scoreboard_colors.json'), 'w', encoding='utf-8') as _cf:
                json.dump(self._colors_for_export(), _cf, ensure_ascii=False)
        except Exception:
            pass
        # Write scores to shared file for web server
        self._write_scores_file()
    
    def update_score_animations(self):
        """Update animated scores towards their targets"""
        decimal_display = self.config['style']['decimal_display']['selected']
        increment = 0.1 if decimal_display else 1.0
        
        needs_redraw = False
        for player_name in list(self.target_scores.keys()):
            if player_name not in self.animated_scores:
                self.animated_scores[player_name] = self.target_scores[player_name]
                continue
            
            current = self.animated_scores[player_name]
            target = self.target_scores[player_name]
            
            if abs(target - current) < 0.01:  # Close enough
                self.animated_scores[player_name] = target
                continue
            
            # Calculate step towards target
            diff = target - current
            if abs(diff) <= increment:
                # Final step
                self.animated_scores[player_name] = target
            else:
                # Increment towards target
                if diff > 0:
                    self.animated_scores[player_name] = current + increment
                else:
                    self.animated_scores[player_name] = current - increment
            
            needs_redraw = True
        
        # Redraw if any scores are animating
        if needs_redraw and not self.dragging:
            self.redraw_window()
    
    def update_highlight_fades(self):
        """Update highlight fade animations"""
        # Calculate fade speed: 0.1 per frame at 50ms = 2.0 per second = 0.5 second total
        # For different fade durations: speed = 1.0 / (HIGHLIGHT_FADE_DURATION * 20 updates/sec)
        fade_speed = 1.0 / (HIGHLIGHT_FADE_DURATION * 20)  # 20 updates per second (50ms intervals)
        
        needs_redraw = False
        for player_name in list(self.highlight_fade_target.keys()):
            if player_name not in self.highlight_fade_alpha:
                self.highlight_fade_alpha[player_name] = self.highlight_fade_target[player_name]
                continue
            
            current = self.highlight_fade_alpha[player_name]
            target = self.highlight_fade_target[player_name]
            
            if abs(target - current) < 0.01:  # Close enough
                self.highlight_fade_alpha[player_name] = target
                continue
            
            # Calculate step towards target
            diff = target - current
            if abs(diff) <= fade_speed:
                # Final step
                self.highlight_fade_alpha[player_name] = target
            else:
                # Fade towards target
                if diff > 0:
                    self.highlight_fade_alpha[player_name] = current + fade_speed
                else:
                    self.highlight_fade_alpha[player_name] = current - fade_speed
            
            needs_redraw = True
        
        # Redraw if any highlights are fading
        if needs_redraw and not self.dragging:
            self.redraw_window()
    
    def redraw_window(self):
        """Redraw the entire scoreboard"""
        if not self.cached_data:
            return
        
        # Clear cached column widths so they get recalculated
        self.extended_stats_widths = {}
        
        # Update grid spacing with current scaling factor
        column_spacing = self.config['style'].get('column_spacing', {}).get('selected', 10)
        self.score_grid.setHorizontalSpacing(int(column_spacing * self.scaling_factor))
        row_spacing = self.config['style'].get('row_spacing', {}).get('selected', 3)
        self.score_grid.setVerticalSpacing(row_spacing)
        
        # Clear old score labels
        for label in self.score_labels:
            self.score_grid.removeWidget(label)
            label.hide()
            label.deleteLater()
        self.score_labels.clear()
        
        # Update rules
        rules_font = self.config['style']['rules_font']['selected']
        auto_format = self.config['style']['auto_format_rules']['selected']
        rules_text = self.cached_data[0][0] if self.cached_data and self.cached_data[0] else ""
        rules_empty = not rules_text.strip()

        if rules_empty:
            # No rules content — hide both widgets entirely
            self.rules_title.hide()
            self.rules_text_container.hide()
            if hasattr(self, 'rules_labels'):
                for label in self.rules_labels:
                    label.hide()
                    label.deleteLater()
                self.rules_labels = []
            self.rules_width = 0
        elif auto_format:
            # Detect markdown: any heading, inline marker, or bullet prefix
            _md_pattern = re.compile(
                r'^#+ |^>+ |'
                r'\*\*.+?\*\*|__[^_].+?__|~~.+?~~|'
                r'(?<!\*)\*(?!\*).+?(?<!\*)\*(?!\*)|'
                r'(?<!_)_(?!_).+?(?<!_)_(?!_)|'
                r'^[-\*] ',
                re.MULTILINE
            )
            use_markdown = bool(_md_pattern.search(rules_text))

            rules_scale = self.config['style'].get('rules_scale', {}).get('selected', 100) / 100.0
            outline_thickness = self.config['style'].get('outline_thickness', {}).get('selected', 0)
            outline_enabled = outline_thickness > 0

            if use_markdown:
                # Markdown mode: title widget unused, all lines go through container
                self.rules_title.hide()
                if self.end_toggle:
                    self.rules_text_container.hide()
                else:
                    self.rules_text_container.show()

                if hasattr(self, 'rules_labels'):
                    for label in self.rules_labels:
                        label.hide()
                        label.deleteLater()
                    self.rules_labels.clear()
                else:
                    self.rules_labels = []

                base_size = int(16 * self.scaling_factor * rules_scale)
                lines = rules_text.split('\n')
                max_width = 0

                indent_px = int(10 * self.scaling_factor * rules_scale)

                def _md_parse_line(raw_line):
                    """Return (font_size, indent_depth, inner_text)."""
                    # Count leading > for indent depth
                    indent_m = re.match(r'^(>+) ?(.*)', raw_line)
                    if indent_m:
                        depth = len(indent_m.group(1))
                        raw_line = indent_m.group(2)
                    else:
                        depth = 0
                    # Heading scale
                    h_m = re.match(r'^(#+) (.*)', raw_line)
                    if h_m:
                        level = len(h_m.group(1))
                        scale = 1.5 * (0.8 ** (level - 1))
                        return max(int(base_size * scale), 1), depth, h_m.group(2)
                    return base_size, depth, raw_line

                def _md_inline_to_html(text):
                    if text.startswith('- ') or text.startswith('* '):
                        text = '\u2022 ' + text[2:]
                    text = re.sub(r'~~(.+?)~~', r'<s>\1</s>', text)
                    text = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', text)
                    text = re.sub(r'__(.+?)__', r'<u>\1</u>', text)
                    text = re.sub(r'(?<!\*)\*(?!\*)(.+?)(?<!\*)\*(?!\*)', r'<i>\1</i>', text)
                    text = re.sub(r'(?<!_)_(?!_)(.+?)(?<!_)_(?!_)', r'<i>\1</i>', text)
                    return text

                def _strip_html(text):
                    return re.sub(r'<[^>]+>', '', text)

                for line in lines:
                    font_size, depth, inner = _md_parse_line(line)
                    font = QFont(rules_font, font_size)
                    html_inner = _md_inline_to_html(inner)
                    plain_inner = _strip_html(html_inner)

                    label = OutlinedLabel()
                    label.setFont(font)
                    label.setAlignment(Qt.AlignmentFlag.AlignLeft)
                    label.setStyleSheet(self.get_text_style())
                    label.setTextInteractionFlags(Qt.TextInteractionFlag.NoTextInteraction)
                    label.setContentsMargins(depth * indent_px, 0, 0, 0)

                    if outline_enabled:
                        label.setTextFormat(Qt.TextFormat.PlainText)
                        label.setText(plain_inner if plain_inner else " ")
                    else:
                        label.setTextFormat(Qt.TextFormat.RichText)
                        label.setText(html_inner if html_inner else " ")

                    self.rules_text_layout.addWidget(label)
                    self.rules_labels.append(label)
                    metrics = QFontMetrics(font)
                    line_width = depth * indent_px + metrics.horizontalAdvance(plain_inner if plain_inner else " ")
                    max_width = max(max_width, line_width)

                self.rules_width = max_width + 10
            else:
                # Classic autoformat mode
                if self.end_toggle:
                    self.rules_text_container.hide()
                else:
                    self.rules_text_container.show()
                first_line = rules_text.split('\n')[0]
                title_size = 20
                title_weight = QFont.Weight.Bold
                self.rules_title.setFont(QFont(rules_font, int(title_size * self.scaling_factor * rules_scale), title_weight))
                self.rules_title.setText(first_line)
                self.rules_title.setStyleSheet(self.get_text_style(underline=True))
                self.rules_title.setAlignment(Qt.AlignmentFlag.AlignLeft)
                remaining_lines = '\n'.join(rules_text.split('\n')[1:])
                html_text = remaining_lines
                bold_patterns = []
                for mod in ["", "+"]:
                    for num in ["½", "1", "2", "3", "4", "5"]:
                        for pt in ["PT", "PTs"]:
                            bold_patterns.append(f"{mod}{num} {pt}")
                for pattern in bold_patterns:
                    html_text = html_text.replace(pattern, f"<b>{pattern}</b>")
                html_text = re.sub(r'\(([^)]+)\)', r'(<i>\1</i>)', html_text)
                lines = remaining_lines.split('\n')
                for i in range(len(lines) - 1):
                    if lines[i].strip() == "" and lines[i + 1].strip() != "":
                        target_line = lines[i + 1]
                        html_text = html_text.replace(target_line, f"<i><u>{target_line}</u></i>", 1)
                        break
                lines_html = html_text.split('\n')
                if self.end_toggle:
                    self.rules_title.hide()
                else:
                    self.rules_title.show()

                if hasattr(self, 'rules_labels'):
                    for label in self.rules_labels:
                        label.hide()
                        label.deleteLater()
                    self.rules_labels.clear()
                else:
                    self.rules_labels = []

                font = QFont(rules_font, int(16 * self.scaling_factor * rules_scale))
                max_width = 0

                for line_html in lines_html:
                    label = OutlinedLabel()
                    label.setFont(font)
                    label.setAlignment(Qt.AlignmentFlag.AlignLeft)
                    label.setStyleSheet(self.get_text_style())
                    label.setTextInteractionFlags(Qt.TextInteractionFlag.NoTextInteraction)

                    if outline_enabled:
                        label.setTextFormat(Qt.TextFormat.PlainText)
                        plain_text = re.sub(r'<[^>]+>', '', line_html)
                        label.setText(plain_text if plain_text else " ")
                    else:
                        label.setTextFormat(Qt.TextFormat.RichText)
                        label.setText(line_html if line_html else " ")

                    self.rules_text_layout.addWidget(label)
                    self.rules_labels.append(label)
                    plain_text = re.sub(r'<[^>]+>', '', line_html)
                    metrics = QFontMetrics(font)
                    line_width = metrics.horizontalAdvance(plain_text if plain_text else " ")
                    max_width = max(max_width, line_width)

                self.rules_width = max_width + 10
        else:
            # Autoformat OFF: plain text, no processing
            self.rules_title.hide()
            if self.end_toggle:
                self.rules_text_container.hide()
            else:
                self.rules_text_container.show()

            if hasattr(self, 'rules_labels'):
                for label in self.rules_labels:
                    label.hide()
                    label.deleteLater()
                self.rules_labels.clear()
            else:
                self.rules_labels = []

            rules_scale = self.config['style'].get('rules_scale', {}).get('selected', 100) / 100.0
            font = QFont(rules_font, int(16 * self.scaling_factor * rules_scale))
            lines = rules_text.split('\n')
            max_width = 0

            for line in lines:
                label = OutlinedLabel()
                label.setFont(font)
                label.setAlignment(Qt.AlignmentFlag.AlignLeft)
                label.setStyleSheet(self.get_text_style())
                label.setTextInteractionFlags(Qt.TextInteractionFlag.NoTextInteraction)
                label.setTextFormat(Qt.TextFormat.PlainText)
                label.setText(line if line else " ")
                self.rules_text_layout.addWidget(label)
                self.rules_labels.append(label)
                metrics = QFontMetrics(font)
                line_width = metrics.horizontalAdvance(line if line else " ")
                max_width = max(max_width, line_width)

            self.rules_width = max_width + 10
        
        # Set minimum width to prevent rules from wrapping
        self.rules_text_container.setMinimumWidth(self.rules_width)
        
        # Score table
        if len(self.cached_data) > 1:
            display_data = self.cached_data[1:]  # Skip rules row
            score_font = self.config['style']['score_font']['selected']
            text_bold = self.config['style']['text_bold']['selected']
            
            # Check for TEAM column
            headers = display_data[0] if display_data else []
            team_col_idx = headers.index("TEAM") if "TEAM" in headers else -1
            
            # Find columns to exclude (COLOR columns and optionally TEAM)
            excluded_cols = set()
            for i, header in enumerate(headers):
                if "COLOR" in header.upper():
                    excluded_cols.add(i)
            # Exclude TEAM column from extended stats
            if self.extended_stats and team_col_idx >= 0:
                excluded_cols.add(team_col_idx)
            
            # Determine column count (with extended stats, excluding filtered columns)
            if self.extended_stats:
                max_cols = len(headers) - len(excluded_cols)
            else:
                max_cols = 2
            
            # Calculate maximum score column width needed
            decimal_display = self.config['style']['decimal_display']['selected']
            min_width = 75 if decimal_display else 50
            scaled_min_width = int(min_width * self.scaling_factor)
            score_scale = self.config['style'].get('score_scale', {}).get('selected', 100) / 100.0
            score_label_font = QFont(score_font, int(20 * self.scaling_factor * score_scale))
            metrics = QFontMetrics(score_label_font)
            outline_thickness = self.config['style']['outline_thickness']['selected']
            outline_width = int(outline_thickness * self.scaling_factor) if outline_thickness > 0 else 0
            
            max_score_width = scaled_min_width
            # Check header width
            if headers:
                text_width = metrics.horizontalAdvance(headers[0]) + outline_width
                max_score_width = max(max_score_width, text_width)
            # Check all score values
            for row in display_data[1:]:
                if len(row) > 0 and row[0]:
                    text_width = metrics.horizontalAdvance(str(row[0])) + outline_width
                    max_score_width = max(max_score_width, text_width)
            
            # Store for use during rendering
            self.score_column_width = max_score_width
            
            player_rows = [row for row in display_data[1:] if len(row) >= 2]
            teams = {}
            if team_col_idx >= 0:
                for row in player_rows:
                    team_name = str(row[team_col_idx] or "").strip() if len(row) > team_col_idx else ""
                    teams.setdefault(team_name, []).append(row)
            self.has_teams = any(teams)

            hide_zeros = self.config['style'].get('hide_zero_scores', {}).get('selected', True)

            def visible(row):
                if hide_zeros:
                    try:
                        score = float(row[0].replace('½', '.5')) if row[0] else 0
                        return score != 0
                    except (ValueError, AttributeError):
                        pass
                return True

            current_row = 1
            if self.has_teams:
                style = self.config['style']
                show_team_headers = style['team_headers_enabled']['selected']
                group_no_team = style['no_team_enabled']['selected']
                if not group_no_team and "" in teams:
                    teams[""] = teams.pop("")

                self._add_column_header_row(headers, 0, max_cols, score_font, excluded_cols)
                margins = self.content_layout.contentsMargins()
                horizontal_margins = margins.left() + margins.right()
                configured_width = int(style['scoreboard_min_width']['selected'] * self.scaling_factor)
                header_width = max(
                    max(self.minimumWidth(), configured_width) - horizontal_margins,
                    self.score_grid.sizeHint().width(),
                    0 if self.end_toggle else self.rules_width,
                )
                header_width = min(header_width, self.maximumWidth() - horizontal_margins)
                for team_name, team_players in teams.items():
                    visible_players = [row for row in team_players if visible(row)]
                    outside_teams = not team_name and not group_no_team
                    if show_team_headers and not outside_teams:
                        self._add_team_header(
                            team_name or "NO TEAM", team_players, current_row, max_cols, score_font, header_width,
                        )
                        current_row += 1
                    elif visible_players and current_row > 1:
                        self._add_team_separator(current_row, max_cols, outside_teams)
                        current_row += 1

                    for row in visible_players:
                        self._add_player_row(row, current_row, max_cols, score_font, text_bold, excluded_cols)
                        current_row += 1
            else:
                if len(headers) >= 2:
                    self._add_player_row(headers, 0, max_cols, score_font, text_bold, excluded_cols)
                for row in filter(visible, player_rows):
                    self._add_player_row(row, current_row, max_cols, score_font, text_bold, excluded_cols)
                    current_row += 1
        
        # Update footer widget
        if self.footer_widget:
            score_scale = self.config['style'].get('score_scale', {}).get('selected', 100) / 100.0
            footer_font = QFont(self.config['style']['score_font']['selected'], int(16 * self.scaling_factor * score_scale))
            self.footer_widget.setFont(footer_font)
            self.footer_widget.setStyleSheet(self.get_footer_text_style())
            text_color = self.config['style']['text_color']['selected']
            self.footer_widget.set_text_color(text_color)
            if self.config['style']['footer_notes_enabled']['selected']:
                self.footer_widget.show()
            else:
                self.footer_widget.hide()
        
        # Update text outlines for all labels
        self.update_label_outlines()
        
        # Qt shows widgets added to a layout only on a later event, and hidden widgets
        # don't count towards the size. A resize still pending from another redraw could
        # run in between and shrink the board to nothing for a frame, so show them now.
        for label in self.score_labels + self.rules_labels:
            label.show()
        
        # Manually resize to fit content without Qt's built-in size limits
        QTimer.singleShot(0, self._resize_to_contents)
    
    def _resize_to_contents(self):
        """Manually resize window to fit contents without Qt's size limits"""
        # Get the size hint from the layout
        size_hint = self.layout().sizeHint()
        # Respect our maximum size setting, not Qt's internal limits
        max_size = self.maximumSize()
        width = min(size_hint.width(), max_size.width())
        height = min(size_hint.height(), max_size.height())
        # Enforce configured minimum width (rules can still push wider naturally)
        _min_w = int(self.config['style'].get('scoreboard_min_width', {}).get('selected', 200) * self.scaling_factor)
        width = max(width, _min_w)
        self.resize(width, height)
        # Adjust position if window goes off screen (but not during end stats sizing or if too big)
        if not getattr(self, 'sizing_for_end_stats', False):
            # Only try to keep on screen if setting is enabled and window fits
            if self.config['style'].get('keep_on_screen', {}).get('selected', True):
                screen = QApplication.primaryScreen().geometry()
                # Only try to keep on screen if window actually fits
                if self.width() <= screen.width() and self.height() <= screen.height():
                    self._keep_on_screen()
    
    def current_screen_geometry(self):
        """Geometry of the screen the scoreboard is currently on (falls back to primary).

        Popups and the popup-area selector are positioned relative to this so they
        follow the scoreboard onto secondary monitors instead of the main screen.
        If the scoreboard has drifted off all available screens (e.g. a monitor was
        disconnected), pick the screen it most overlaps, then fall back to primary —
        so the selector/popups never land on a screen that no longer exists.
        """
        # Fast path: the window's center sits directly on a screen.
        screen = QApplication.screenAt(self.frameGeometry().center())
        if screen is not None:
            return screen.geometry()

        # Otherwise choose the available screen with the largest overlap.
        window_rect = self.frameGeometry()
        best_screen, best_area = None, 0
        for scr in QApplication.screens():
            inter = scr.geometry().intersected(window_rect)
            area = inter.width() * inter.height()
            if area > best_area:
                best_screen, best_area = scr, area

        chosen = best_screen or QApplication.primaryScreen()
        return chosen.geometry()

    def _keep_on_screen(self):
        """Adjust window position to keep it fully on screen"""
        screen = QApplication.primaryScreen().geometry()
        window_rect = self.frameGeometry()
        
        # Calculate how much the window extends off screen
        off_right = window_rect.right() - screen.right()
        off_left = screen.left() - window_rect.left()
        off_bottom = window_rect.bottom() - screen.bottom()
        off_top = screen.top() - window_rect.top()
        
        # Adjust position if off screen
        new_x = window_rect.x()
        new_y = window_rect.y()
        
        if off_right > 0:
            new_x -= off_right
        elif off_left > 0:
            new_x += off_left
            
        if off_bottom > 0:
            new_y -= off_bottom
        elif off_top > 0:
            new_y += off_top
        
        # Only move if position changed
        if new_x != window_rect.x() or new_y != window_rect.y():
            self.move(new_x, new_y)

    def _add_team_header(self, team_name, team_players, row_idx, max_cols, score_font, header_width):
        style = self.config['style']
        total_suffix = ""
        if style['team_totals_enabled']['selected']:
            total = sum(_parse_score_label(row[0]) for row in team_players)
            points = format_fraction(total, style['decimal_display']['selected'])
            total_suffix = f"[{points} PTs]"

        horizontal_padding = 10
        outline_width = int(style['outline_thickness']['selected'] * self.scaling_factor)
        max_width = max(1, header_width - 2 * horizontal_padding - outline_width)
        score_scale = style.get('score_scale', {}).get('selected', 100) / 100.0
        font_size = max(1, int(22 * self.scaling_factor * score_scale))
        minimum_font_size = min(font_size, max(7, (font_size + 1) // 2))
        font = QFont(score_font, font_size, QFont.Weight.Bold)
        unbroken_total = total_suffix.replace(' ', '\u00a0')
        title = f"{team_name} {unbroken_total}" if total_suffix else team_name
        title_lines = title.splitlines()
        metrics = QFontMetrics(font)
        while font.pointSize() > minimum_font_size and any(
            metrics.horizontalAdvance(line) > max_width for line in title_lines
        ):
            font.setPointSize(font.pointSize() - 1)
            metrics = QFontMetrics(font)
        title = '\n'.join(
            _wrap_text_line(line, font, max_width) if metrics.horizontalAdvance(line) > max_width else line
            for line in title_lines
        )
        # Keep the total together while wrapping, then restore its regular space for display.
        if total_suffix:
            title = title.replace(unbroken_total, total_suffix)

        text_color = style['text_color']['selected']
        bg_color = style['background_color']['selected']
        intensity = style['highlight_intensity']['selected'] / 100.0
        red, green, blue = interpolate_color(bg_color, text_color, intensity)
        alpha = int(adjust_transparency(style['default_transparency']['selected']) * 255)

        label = OutlinedLabel(title)
        label.setTextFormat(Qt.TextFormat.PlainText)
        label.setFont(font)
        label.setStyleSheet(f"""
            color: {self.get_text_color_hex()};
            background-color: rgba({red}, {green}, {blue}, {alpha});
            padding: 5px {horizontal_padding}px;
        """)
        label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.score_grid.addWidget(label, row_idx, 0, 1, max_cols)
        self.score_labels.append(label)

    def _add_team_separator(self, row_idx, max_cols, outside_teams):
        separator = QFrame()
        separator.setFixedHeight(2 if outside_teams else 1)
        separator.setStyleSheet(f"background-color: {self.get_text_color_hex()};")
        self.score_grid.addWidget(separator, row_idx, 0, 1, max_cols)
        self.score_labels.append(separator)

    def _add_column_header_row(self, header_row, row_idx, max_cols, score_font, excluded_cols):
        header_bold = self.config['style'].get('header_bold', {}).get('selected', True)
        header_underline = self.config['style'].get('header_underline', {}).get('selected', True)
        center_headers = self.config['style'].get('center_headers', {}).get('selected', False)

        for j in range(max_cols):
            if j >= len(header_row):
                continue

            display_col = 0
            actual_col = -1
            for col_idx in range(len(header_row)):
                if col_idx in excluded_cols:
                    continue
                if display_col == j:
                    actual_col = col_idx
                    break
                display_col += 1

            if actual_col < 0:
                continue

            label = OutlinedLabel(header_row[actual_col])
            score_scale = self.config['style'].get('score_scale', {}).get('selected', 100) / 100.0
            font_weight = QFont.Weight.Bold if header_bold else QFont.Weight.Normal
            label.setFont(QFont(score_font, int(20 * self.scaling_factor * score_scale), font_weight))
            label.setStyleSheet(self.get_text_style(underline=header_underline))

            if j == 0:
                if center_headers:
                    label.setAlignment(Qt.AlignmentFlag.AlignCenter)
                else:
                    label.setAlignment(Qt.AlignmentFlag.AlignRight)
                label.setFixedWidth(self.score_column_width)
            elif j == 1:
                if center_headers:
                    label.setAlignment(Qt.AlignmentFlag.AlignCenter)
                else:
                    label.setAlignment(Qt.AlignmentFlag.AlignLeft)
            else:
                label.setAlignment(Qt.AlignmentFlag.AlignCenter)
                metrics = QFontMetrics(label.font())
                text_width = metrics.horizontalAdvance(header_row[actual_col])
                column_width = int(text_width + 5)
                self.extended_stats_widths[j] = column_width
                label.setFixedWidth(column_width)

            self.score_grid.addWidget(label, row_idx, j)
            self.score_labels.append(label)
    
    def _add_player_row(self, row, row_idx, max_cols, score_font, text_bold, excluded_cols=None):
        """Helper to add a player row to the score grid"""
        if excluded_cols is None:
            excluded_cols = set()
        
        is_header = (row_idx == 0 and not self.has_teams)
        is_highlighted = (not self.end_toggle and len(row) >= 2 and 
                         row[1] in self.changed_players and 
                         self.score_deltas.get(row[1], "0") != "0")
        
        # If highlighted, create a row container widget with background
        row_widget = QWidget()
        # Store player name as attribute for right-click copy functionality
        player_name = row[1] if len(row) > 1 and not is_header else ""
        row_widget.player_name = player_name
        row_widget.setAttribute(Qt.WidgetAttribute.WA_Hover)
        row_widget.setMouseTracking(True)
        row_layout = QHBoxLayout()
        row_layout.setContentsMargins(0, 0, 0, 0)
        column_spacing = self.config['style'].get('column_spacing', {}).get('selected', 10)
        row_layout.setSpacing(int(column_spacing * self.scaling_factor))
        row_widget.setLayout(row_layout)
        
        # Set background color on the container
        use_player_colors = self.config['style']['highlight_player_colors']['selected']
        player_name = row[1] if len(row) > 1 else ""
        badges = self.player_badges.get(player_name, {})
        custom_badge_data = {}
        if badges:
            custom_badge_data = max(
                badges.values(), key=lambda badge: badge.get("priority", 50)
            )
        custom_badge = custom_badge_data.get("text", "")
        custom_badge_crossed_out = bool(
            custom_badge_data.get("crossed_out", False)
        )
        
        transparency = adjust_transparency(self.config['style']['default_transparency']['selected'])    

        if is_highlighted:
            # Get fade alpha for this player
            fade_alpha = self.highlight_fade_alpha.get(player_name, 1.0)
            alpha = int(transparency * 255 * fade_alpha)
        else:
            # 100% transparent
            alpha = 0
        hover_alpha = int(transparency * 255)  # Hover alpha is always full
        bg_color = self.config['style']['background_color']['selected']
        text_color = self.config['style']['text_color']['selected']
        intensity = self.config['style']['highlight_intensity']['selected'] / 100.0
        hover_color = interpolate_color(bg_color, text_color, intensity + 0.0)

        if use_player_colors and player_name:
            # Check if player has custom colors
            if player_name in self.player_colors:
                player_bg = self.player_colors[player_name].get('bg', '').strip()
            else:
                player_bg = ""
            
            # Generate color from player name if no custom color set
            if not player_bg:
                highlight_rgb = generate_player_color(player_name)
            else:
                highlight_rgb = color_name_to_rgb(player_bg)
        else:
            # Standard highlight color
            highlight_rgb = interpolate_color(bg_color, text_color, intensity)
            # Add hover effect that brightens by 20%
        
        hover_rgb = tuple(min(255, int(c * 1.2)) for c in hover_color)
        row_widget.setStyleSheet(f"""
            QWidget {{
                background-color: rgba({highlight_rgb[0]}, {highlight_rgb[1]}, {highlight_rgb[2]}, {alpha});
            }}
            QWidget:hover {{
                background-color: rgba({hover_rgb[0]}, {hover_rgb[1]}, {hover_rgb[2]}, {hover_alpha});
            }}
        """)
        
        display_col = 0  # Track the display column position
        header_bold = self.config['style'].get('header_bold', {}).get('selected', True)
        header_underline = self.config['style'].get('header_underline', {}).get('selected', True)
        center_headers = self.config['style'].get('center_headers', {}).get('selected', False)
        for j in range(len(row)):
            # Skip excluded columns
            if j in excluded_cols:
                continue
            # Stop if we've reached max columns
            if display_col >= max_cols:
                break
            text = row[j]
            font_size = int(20 * self.scaling_factor)
            # Header font weight logic (center_headers only affects alignment)
            if is_header and header_bold:
                font_weight = QFont.Weight.Bold
            elif is_header:
                font_weight = QFont.Weight.Normal
            elif is_highlighted:
                # Check if we're fading out
                fade_alpha = self.highlight_fade_alpha.get(player_name, 1.0)
                is_fading_out = fade_alpha < 0.5
                # Use normal weight when fading out, otherwise use bold if enabled or highlighted
                if is_fading_out:
                    font_weight = QFont.Weight.Bold if text_bold else QFont.Weight.Normal
                else:
                    font_weight = QFont.Weight.Bold
            elif text_bold:
                font_weight = QFont.Weight.Bold
            else:
                font_weight = QFont.Weight.Normal
            decimal_display = self.config['style']['decimal_display']['selected']
            # Format score in column 0 - use animated score if available
            if j == 0 and not is_header:
                # Check if this player has an animated score
                if player_name and player_name in self.animated_scores:
                    animated_value = self.animated_scores[player_name]
                    text = format_fraction(animated_value, decimal_display)
                else:
                    text = format_fraction(text, decimal_display)
            # Add delta for highlighted players in column 1 (name)
            if j == 1 and is_highlighted:
                show_changes = self.config['style'].get('show_score_changes', {}).get('selected', True)
                # Only show delta text if not fading out (fade alpha > 0.5)
                is_fading_out = self.highlight_fade_alpha.get(player_name, 1.0) < 0.5
                if show_changes and not is_fading_out:
                    delta = self.score_deltas.get(row[1], "0")
                    if delta != "0":
                        if "-" not in delta:
                            text = f"[+{delta}]{text}"
                        else:
                            text = f"[{delta}]{text}"
            # Create label
            label = OutlinedLabel(text)
            score_scale = self.config['style'].get('score_scale', {}).get('selected', 100) / 100.0
            label.setFont(QFont(score_font, int(font_size * score_scale), font_weight))
            # Truncate player names dynamically based on width
            if j == 1 and not is_header:
                # Calculate max width based on rules width minus score column and spacing
                score_col_width = (75 if decimal_display else 50) * self.scaling_factor
                # Account for outline width when truncating
                outline_thickness = self.config['style'].get('outline_thickness', {}).get('selected', 0)
                outline_padding = int(outline_thickness * self.scaling_factor * 2) if outline_thickness > 0 else 0
                column_spacing = self.config['style'].get('column_spacing', {}).get('selected', 5)
                spacing_width = int(column_spacing * self.scaling_factor)
                # Reserve space for the checkmark/question mark/buzz rank/lock if applicable
                check_width = 0
                if player_name and (player_name in self.submitted_names or player_name in self.served_names or player_name in self.buzz_order or player_name == self.skip_granted_name or player_name in self.buzzer_locked_names or custom_badge):
                    check_font_size = int(14 * self.scaling_factor)
                    check_metrics = QFontMetrics(QFont(score_font, check_font_size, QFont.Weight.Bold))
                    # Use widest likely label: buzz rank up to '99', skip icon, lock, or checkmark
                    if player_name in self.buzzer_locked_names:
                        sample = "99"
                    elif player_name == self.skip_granted_name:
                        sample = ">>?"
                    elif custom_badge:
                        sample = custom_badge
                    elif player_name in self.buzz_order:
                        sample = str(self.buzz_order.get(player_name, "\u2713"))
                    else:
                        sample = "\u2713"
                    check_width = check_metrics.horizontalAdvance(sample) + int(8 * self.scaling_factor)
                # Use actual score column width if available
                actual_score_width = getattr(self, 'score_column_width', score_col_width)
                _rw = getattr(self, 'rules_width', 0)
                _min_w = int(self.config['style'].get('scoreboard_min_width', {}).get('selected', 200) * self.scaling_factor)
                # Subtract content_layout margins (5px each side = 10px) when using window width
                _inner_width = max(_rw if _rw > 0 else max(self.width() - 10, 100), _min_w)
                max_width = int(_inner_width - actual_score_width - spacing_width * 2 - outline_padding - check_width)
                metrics = QFontMetrics(label.font())
                if metrics.horizontalAdvance(text) > max_width:
                    # Binary search for the right length
                    ellipsis = "…"
                    left, right = 0, len(text)
                    best_text = text
                    while left < right:
                        mid = (left + right + 1) // 2
                        truncated = text[:mid] + ellipsis
                        if metrics.horizontalAdvance(truncated) <= max_width:
                            best_text = truncated
                            left = mid
                        else:
                            right = mid - 1
                    text = best_text
                    label.setText(text)
            # Header underline logic (center_headers only affects alignment)
            if is_header:
                underline = header_underline
                label.setStyleSheet(self.get_text_style(underline=underline))
            elif is_highlighted:
                # Check if using player colors
                use_player_colors = self.config['style']['highlight_player_colors']['selected']
                player_name = row[1] if len(row) > 1 else ""
                
                # Check if we're fading out
                fade_alpha = self.highlight_fade_alpha.get(player_name, 1.0)
                is_fading_out = fade_alpha < 0.5
                
                # Use default text color when fading out, otherwise use contrasting color
                if is_fading_out:
                    text_rgb = color_name_to_rgb(self.config['style']['text_color']['selected'])
                elif use_player_colors and player_name:
                    # Check if player has custom text color
                    if player_name in self.player_colors:
                        player_text_color = self.player_colors[player_name].get('text', '').strip()
                    else:
                        player_text_color = ""
                    # Generate contrasting text color if no custom color set
                    if player_text_color:
                        text_rgb = color_name_to_rgb(player_text_color)
                    else:
                        # Get the background color we used for this player and generate contrasting text
                        if player_name in self.player_colors:
                            player_bg = self.player_colors[player_name].get('bg', '').strip()
                        else:
                            player_bg = ""
                        if not player_bg:
                            bg_rgb = generate_player_color(player_name)
                        else:
                            bg_rgb = color_name_to_rgb(player_bg)
                        text_rgb = get_contrasting_text_color(bg_rgb, player_name)
                else:
                    text_rgb = color_name_to_rgb(self.config['style']['text_color']['selected'])
                label.setStyleSheet(f"""
                    color: rgb({text_rgb[0]}, {text_rgb[1]}, {text_rgb[2]});
                    background-color: transparent;
                """)
            else:
                label.setStyleSheet(self.get_text_style())
            
            # Alignment and sizing
            if display_col == 0:
                # Center headers if setting is enabled, otherwise right-align
                if is_header and center_headers:
                    label.setAlignment(Qt.AlignmentFlag.AlignCenter)
                else:
                    label.setAlignment(Qt.AlignmentFlag.AlignRight)
                # Use pre-calculated max score width for consistency
                label.setFixedWidth(self.score_column_width)
            elif display_col == 1:
                # Center headers if setting is enabled
                if is_header and center_headers:
                    label.setAlignment(Qt.AlignmentFlag.AlignCenter)
                else:
                    label.setAlignment(Qt.AlignmentFlag.AlignLeft)
                # No forced min/max width on name label — truncation handles overflow
            else:
                label.setAlignment(Qt.AlignmentFlag.AlignCenter)
                # Calculate width based on header text if available
                if is_header and hasattr(self, 'extended_stats_widths'):
                    # Store calculated width for this column
                    metrics = QFontMetrics(label.font())
                    text_width = metrics.horizontalAdvance(text)
                    # Add padding (2.5px on each side) - font is already scaled, don't scale again
                    column_width = int(text_width + 5)
                    # Store for data rows to use
                    self.extended_stats_widths[display_col] = column_width
                    label.setFixedWidth(column_width)
                elif hasattr(self, 'extended_stats_widths') and display_col in self.extended_stats_widths:
                    # Use stored width from header
                    label.setFixedWidth(self.extended_stats_widths[display_col])
                else:
                    # Fallback to fixed width
                    label.setFixedWidth(int(150 * self.scaling_factor))
            
            # Add to appropriate container
            if not is_header:
                # Set outline for this label
                outline_thickness = self.config['style'].get('outline_thickness', {}).get('selected', 0)
                outline_width = int(outline_thickness * self.scaling_factor)
                text_outline = outline_thickness > 0
                
                # Determine outline color based on whether player colors are used
                use_player_colors = self.config['style']['highlight_player_colors']['selected']
                if is_highlighted and use_player_colors and player_name:
                    # Use the player's background color for outline (same as row background)
                    if player_name in self.player_colors:
                        player_bg = self.player_colors[player_name].get('bg', '').strip()
                    else:
                        player_bg = ""
                    
                    if not player_bg:
                        outline_rgb = generate_player_color(player_name)
                    else:
                        outline_rgb = color_name_to_rgb(player_bg)
                    
                    # Store custom outline color on the label so update_label_outlines preserves it
                    outline_color = QColor(*outline_rgb)
                    if isinstance(label, OutlinedLabel):
                        label.custom_outline_color = outline_color
                        label.set_outline(text_outline, width=outline_width, color=outline_color)
                else:
                    # Use default background color
                    bg_color_name = self.config['style']['background_color']['selected']
                    outline_rgb = color_name_to_rgb(bg_color_name)
                    
                    if isinstance(label, OutlinedLabel):
                        label.set_outline(text_outline, width=outline_width, color=QColor(*outline_rgb))
                
                row_layout.addWidget(label)
            else:
                self.score_grid.addWidget(label, row_idx, display_col)
                self.score_labels.append(label)
            
            display_col += 1
        
        # If highlighted row, add the container widget to the grid spanning all columns
        if not is_header:
            # Floating checkmark/question mark/buzz rank/lock for web player status
            has_icon = (
                player_name and (
                    player_name in self.submitted_names
                    or player_name in self.served_names
                    or player_name in self.buzz_order
                    or player_name == self.skip_granted_name
                    or player_name in self.buzzer_locked_names
                    or custom_badge
                )
            )
            if has_icon:
                is_buzzer_locked = player_name in self.buzzer_locked_names
                if is_buzzer_locked:
                    symbol = "\uE72E"
                    alpha = 220
                elif player_name == self.skip_granted_name:
                    symbol = "\u25B6\u25B6?"
                    alpha = 220
                elif custom_badge:
                    symbol = custom_badge
                    alpha = 220
                elif player_name in self.buzz_order:
                    symbol = str(self.buzz_order[player_name])
                    alpha = 240
                elif player_name in self.submitted_names:
                    symbol = "\u2713"
                    alpha = 160
                else:
                    symbol = "?"
                    alpha = 100
                check = (
                    StatusBadgeLabel(symbol, crossed_out=custom_badge_crossed_out)
                    if custom_badge else QLabel(symbol)
                )
                check_font_size = int(14 * self.scaling_factor)
                check_font_family = "Segoe MDL2 Assets" if is_buzzer_locked else score_font
                check_font = QFont(check_font_family, check_font_size, QFont.Weight.Bold)
                check.setFont(check_font)
                slot_font = QFont(score_font, check_font_size, QFont.Weight.Bold)
                slot_width = QFontMetrics(slot_font).horizontalAdvance("99") + int(8 * self.scaling_factor)
                symbol_width = QFontMetrics(check_font).horizontalAdvance(symbol) + int(4 * self.scaling_factor)
                check_fixed_width = max(slot_width, symbol_width)
                check.setFixedWidth(check_fixed_width)
                check.setMaximumWidth(check_fixed_width)
                check.setAlignment(Qt.AlignmentFlag.AlignCenter)
                text_color_rgb = color_name_to_rgb(self.config['style']['text_color']['selected'])
                if isinstance(check, StatusBadgeLabel):
                    check.set_strike_color(QColor(*text_color_rgb, alpha))
                check.setStyleSheet(
                    f"color: rgba({text_color_rgb[0]}, {text_color_rgb[1]}, {text_color_rgb[2]}, {alpha});"
                    "background: transparent;"
                )
                row_layout.addWidget(check)
            self.score_grid.addWidget(row_widget, row_idx, 0, 1, max_cols)
            self.score_labels.append(row_widget)

    # ========== MOUSE EVENTS ==========
    def mousePressEvent(self, event):
        # Clear focus from footer when clicking elsewhere
        if self.footer_widget and self.footer_widget.hasFocus():
            self.footer_widget.clearFocus()

        if event.button() == Qt.MouseButton.RightButton:
            # Right + Left held simultaneously = toggle extended stats (keep as hidden combo)
            if event.buttons() & Qt.MouseButton.LeftButton:
                self.toggle_extended_stats()
                return
            self._show_context_menu(event.globalPosition().toPoint(), event.pos())
            return

        if event.button() == Qt.MouseButton.LeftButton:
            if event.buttons() & Qt.MouseButton.RightButton:
                self.toggle_extended_stats()
            else:
                self.dragging = True
                self.drag_position = event.globalPosition().toPoint() - self.frameGeometry().topLeft()
        elif event.button() == Qt.MouseButton.MiddleButton:
            self.toggle_global_shortcuts()

    def _show_context_menu(self, global_pos, local_pos):
        """Show the right-click context menu."""
        _MENU_STYLE = (
            "QMenu { background:#1e1e1e; color:#ddd; border:1px solid #555; }"
            "QMenu::item { padding:6px 22px; }"
            "QMenu::item:selected { background:#2a3a5a; }"
            "QMenu::separator { height:1px; background:#444; margin:3px 8px; }"
            "QMenu::indicator { width:0px; height:0px; }"
        )
        menu = QMenu(self)
        menu.setStyleSheet(_MENU_STYLE)
        menu.setToolTipsVisible(True)

        _HWND_NOTOPMOST = -2
        _HWND_TOPMOST   = -1
        _SWP_NOSIZE     = 0x0001
        _SWP_NOMOVE     = 0x0002
        hwnd = int(self.winId())

        # Drop scoreboard topmost, then set the menu topmost once it has a native window
        self.stay_on_top_timer.stop()
        ctypes.windll.user32.SetWindowPos(hwnd, _HWND_NOTOPMOST, 0, 0, 0, 0, _SWP_NOSIZE | _SWP_NOMOVE)

        def _raise_menu():
            QTimer.singleShot(0, lambda: ctypes.windll.user32.SetWindowPos(
                int(menu.winId()), _HWND_TOPMOST, 0, 0, 0, 0, _SWP_NOSIZE | _SWP_NOMOVE))
        menu.aboutToShow.connect(_raise_menu)

        # Copy player name if right-clicked over a player widget
        widget = self.childAt(local_pos)
        player_name = None
        w = widget
        while w and w != self:
            if hasattr(w, 'player_name') and w.player_name:
                player_name = w.player_name
                break
            w = w.parentWidget()
        if player_name:
            copy_act = menu.addAction(f"Copy \"{player_name}\"")
            copy_act.setToolTip("Copy this player's name to the clipboard.")
            copy_act.triggered.connect(lambda: QApplication.clipboard().setText(player_name))
            menu.addSeparator()

        settings_act = menu.addAction(f"⚙ Open Settings  (v{VERSION})", self.show_config_popup)
        settings_act.setToolTip("Open the scoreboard appearance and behaviour settings.")
        cp_act = menu.addAction("🎮 Open Control Panel", self.show_player_manager)
        cp_act.setToolTip("Open the player management control panel.")
        arch_act = menu.addAction("🗄  Archive Session", self._archive_from_menu)
        arch_act.setToolTip("Archive current Data rows to Past Sessions and clear Data. Host comes from Settings > Archive Host.")
        menu.addSeparator()

        # Toggle actions — checked state reflects current status
        _CHECKED_STYLE = "QMenu::item:checked { background:#1a3550; color:#7ec8e3; font-weight:bold; }"
        menu.setStyleSheet(_MENU_STYLE + _CHECKED_STYLE)

        ext_act = menu.addAction("📊  Toggle Extended Stats")
        ext_act.setCheckable(True)
        ext_act.setChecked(bool(self.extended_stats))
        ext_act.setToolTip("Show additional data columns from the spreadsheet alongside scores.")
        ext_act.triggered.connect(self.toggle_extended_stats)
    
        end_act = menu.addAction("🏁  Toggle End Stats")
        end_act.setCheckable(True)
        end_act.setChecked(bool(self.end_toggle))
        end_act.setToolTip("Show extended information, while maximizing the scoreboard and hiding the rules.")
        end_act.triggered.connect(self.toggle_end_stats)

        sc_act = menu.addAction("⌨  Toggle Shortcuts")
        sc_act.setCheckable(True)
        sc_act.setChecked(bool(self.global_shortcuts_enabled))
        sc_act.setToolTip("Enable or disable global keyboard shortcuts (e.g. C, +, -, arrow keys).")
        sc_act.triggered.connect(self.toggle_global_shortcuts)

        menu.addSeparator()

        # Scale submenu — current level highlighted
        scale_menu = menu.addMenu("🔍  Scale")
        scale_menu.setStyleSheet(_MENU_STYLE + _CHECKED_STYLE)
        scale_menu.setToolTipsVisible(True)
        for i, lvl in enumerate(self.scaling_levels):
            lbl = f"{int(lvl * 100)}%"
            act = scale_menu.addAction(lbl)
            act.setCheckable(True)
            act.setChecked(i == self.current_scale_index)
            act.setToolTip(f"Set the scoreboard scale to {int(lvl * 100)}%.")
            idx = i  # capture
            act.triggered.connect(lambda checked, x=idx: self._set_scale_index(x))

        # Opacity submenu — steps of 10%, current level highlighted
        opacity_menu = menu.addMenu("🔆  Opacity")
        opacity_menu.setStyleSheet(_MENU_STYLE + _CHECKED_STYLE)
        opacity_menu.setToolTipsVisible(True)
        current_trans = self.config['style']['default_transparency']['selected']
        current_pct = int(round(current_trans * 100 / 10)) * 10  # nearest 10%
        for pct in range(100, 0, -10):
            act = opacity_menu.addAction(f"{pct}%")
            act.setCheckable(True)
            act.setChecked(pct == current_pct)
            act.setToolTip(f"Set scoreboard opacity to {pct}%.")
            val = pct / 100
            act.triggered.connect(lambda checked, v=val: self._set_transparency(v))

        menu.addSeparator()
        screenshot_menu = menu.addMenu("📷  Screenshot")
        screenshot_menu.setStyleSheet(_MENU_STYLE)
        screenshot_menu.setToolTipsVisible(True)
        fs_act = screenshot_menu.addAction("Fullscreen", self._screenshot_fullscreen)
        fs_act.setToolTip("Capture the entire screen and copy it to the clipboard.")
        sb_rules_act = screenshot_menu.addAction("Scoreboard (with rules)", self._screenshot_scoreboard_with_rules)
        sb_rules_act.setToolTip("Capture the scoreboard including the rules section and copy it to the clipboard.")
        sb_act = screenshot_menu.addAction("Scoreboard (without rules)", self._screenshot_scoreboard)
        sb_act.setToolTip("Capture just the scoreboard area (rules excluded) and copy it to the clipboard.")

        menu.addSeparator()
        gh_act = menu.addAction("🔗  View on GitHub", lambda: webbrowser.open("https://github.com/ualkotob/universal-scoreboard"))
        gh_act.setToolTip("Open the project's GitHub repository in your browser.")
        upd_act = menu.addAction("🔄  Check for Updates", lambda: self.check_for_update(silent_if_current=False))
        upd_act.setToolTip("Check GitHub for a newer version of Universal Scoreboard.")
        menu.addSeparator()
        close_act = menu.addAction("✖  Close", self.close)
        close_act.setToolTip("Close the scoreboard.")

        menu.exec(global_pos)

        # Restore topmost
        ctypes.windll.user32.SetWindowPos(hwnd, _HWND_TOPMOST, 0, 0, 0, 0, _SWP_NOSIZE | _SWP_NOMOVE)
        self.stay_on_top_timer.start()

    def _archive_from_menu(self):
        """Archive the current session from the right-click menu.

        Mirrors the Control Panel's ARCHIVE button (PlayerManagerDialog._archive_session):
        confirm, run archive_current_session on a worker thread, poll for completion.
        """
        host = str(self.config['style'].get('archive_host_name', {}).get('selected', '')).strip()
        reply = QMessageBox.question(
            self,
            "Archive Session",
            "Are you sure you want to archive the session, and clear the data?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
            QMessageBox.StandardButton.No,
        )
        if reply != QMessageBox.StandardButton.Yes:
            return

        progress = QProgressDialog("Archiving session...", None, 0, 0, self)
        progress.setWindowTitle("Archiving")
        progress.setCancelButton(None)
        progress.setWindowModality(Qt.WindowModality.ApplicationModal)
        progress.setMinimumDuration(0)
        progress.setAutoClose(False)
        progress.setAutoReset(False)
        progress.setFixedSize(progress.sizeHint())
        progress.show()

        state = {"done": False, "ok": False, "error": ""}

        def _worker():
            try:
                state["ok"] = bool(self.archive_current_session(host))
            except Exception as ex:
                state["error"] = str(ex)
                state["ok"] = False
            finally:
                state["done"] = True

        threading.Thread(target=_worker, daemon=True).start()

        def _poll_done():
            if not state["done"]:
                QTimer.singleShot(120, _poll_done)
                return

            try:
                progress.close()
            except Exception:
                pass

            if state["ok"]:
                QMessageBox.information(self, "Archive Complete", "Session archived successfully.")
            else:
                msg = state["error"] or "Archive did not complete. Check console for details."
                QMessageBox.warning(self, "Archive Failed", msg)

        QTimer.singleShot(120, _poll_done)

    def _screenshot_fullscreen(self):
        """Capture the full primary screen and copy to clipboard."""
        screen = QApplication.screenAt(self.geometry().center()) or QApplication.primaryScreen()
        pixmap = screen.grabWindow(0)
        QApplication.clipboard().setPixmap(pixmap)

    def _screenshot_scoreboard_with_rules(self):
        """Capture the full scoreboard window (including rules) and copy to clipboard."""
        screen = QApplication.screenAt(self.geometry().center()) or QApplication.primaryScreen()
        pos = self.mapToGlobal(QPoint(0, 0))
        pixmap = screen.grabWindow(0, pos.x(), pos.y(), self.width(), self.height())
        QApplication.clipboard().setPixmap(pixmap)

    def _screenshot_scoreboard(self):
        """Capture the scoreboard area (excluding rules) and copy to clipboard."""
        screen = QApplication.screenAt(self.geometry().center()) or QApplication.primaryScreen()
        pos = self.mapToGlobal(QPoint(0, 0))
        w, h = self.width(), self.height()

        # Find the bottom edge of the rules section (in window-local coords)
        crop_top = 0
        for widget in (getattr(self, 'rules_title', None), getattr(self, 'rules_text_container', None)):
            if widget and widget.isVisible() and widget.height() > 0:
                bottom_in_window = widget.mapTo(self, QPoint(0, widget.height())).y()
                crop_top = max(crop_top, bottom_in_window)

        pixmap = screen.grabWindow(0, pos.x(), pos.y() + crop_top, w, h - crop_top)
        QApplication.clipboard().setPixmap(pixmap)

    # ── Self-update ──────────────────────────────────────────────────────────

    def _fetch_latest_release(self):
        """Return (tag, download_url, body) for the latest GitHub release, or raise."""
        resp = _requests.get(_API_URL, timeout=10)
        resp.raise_for_status()
        data = resp.json()
        tag  = data.get("tag_name", "")
        body = data.get("body", "").strip()
        url  = next(
            (a["browser_download_url"] for a in data.get("assets", [])
             if a["name"] == "universal_scoreboard.exe"),
            None,
        )
        return tag, url, body

    def check_for_update(self, silent_if_current=True):
        """Check GitHub for a newer release; prompt to install if found."""
        if not _requests_available:
            if not silent_if_current:
                from PyQt6.QtWidgets import QMessageBox
                QMessageBox.warning(self, "Update Check", "The 'requests' library is not installed.\nCannot check for updates.")
            return

        # Manual check clears any previously skipped tag so it always prompts
        if not silent_if_current:
            self.config["skipped_update_tag"] = ""
        self._update_check_was_silent = silent_if_current

        def _worker():
            try:
                tag, url, body = self._fetch_latest_release()
                if not tag:
                    if not silent_if_current:
                        self.command_signal.execute.emit("_update_dialog", ("error", "No release tag found.", None, ""))
                    return
                def _norm(v):
                    try:
                        return tuple(int(x) for x in v.lstrip("v").split("."))
                    except ValueError:
                        return (0,)
                if _norm(tag) <= _norm(VERSION):
                    if not silent_if_current:
                        self.command_signal.execute.emit("_update_dialog", ("up_to_date", tag, None, ""))
                    return
                if silent_if_current and tag == self.config.get("skipped_update_tag", ""):
                    return
                self.command_signal.execute.emit("_update_dialog", ("available", tag, url, body))
            except Exception as e:
                if not silent_if_current:
                    self.command_signal.execute.emit("_update_dialog", ("error", str(e), None, ""))

        threading.Thread(target=_worker, daemon=True).start()

    def _show_up_to_date_dialog(self, tag):
        from PyQt6.QtWidgets import QMessageBox
        QMessageBox.information(self, "Scoreboard Up to Date",
                                f"You are already on the latest version ({tag}).")

    def _show_update_error(self, msg):
        from PyQt6.QtWidgets import QMessageBox
        QMessageBox.warning(self, "Update Check Failed",
                            f"Could not check for updates:\n{msg}\n\nDownload manually:\n{_RELEASES_PAGE}")

    def _prompt_install_update(self, tag, url, body="", is_startup=False):
        from PyQt6.QtWidgets import QMessageBox
        changelog = f"\n\nChangelog:\n{body[:600]}{'…' if len(body) > 600 else ''}" if body else ""
        if not getattr(sys, 'frozen', False):
            result = QMessageBox.question(
                self, "Update Available",
                f"A new version of Universal Scoreboard is available!\n\nVersion: {tag}{changelog}\n\n"
                "Open the GitHub releases page to download it?",
                QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
            )
            if result == QMessageBox.StandardButton.Yes:
                webbrowser.open(_RELEASES_PAGE)
            elif is_startup:
                self.config["skipped_update_tag"] = tag
                self.save_config()
            return
        result = QMessageBox.question(
            self, "Update Available",
            f"A new version of Universal Scoreboard is available!\n\nVersion: {tag}{changelog}\n\n"
            "Download and install it now?\n",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
        )
        if result == QMessageBox.StandardButton.Yes:
            if url:
                threading.Thread(target=self._install_update, args=(tag, url), daemon=True).start()
            else:
                webbrowser.open(_RELEASES_PAGE)
        elif is_startup:
            self.config["skipped_update_tag"] = tag
            self.save_config()

    def _install_update(self, tag, url):
        """Download the new exe, rename the running one aside, put the new one in
        its place, then quit.  Windows locks running exes against
        *overwriting* but allows *renaming*, so we rename first."""
        dest = os.path.abspath(sys.executable)
        tmp  = dest + ".tmp"
        old  = dest + ".old"
        try:
            with _requests.get(url, stream=True, timeout=120) as r:
                r.raise_for_status()
                with open(tmp, "wb") as f:
                    for chunk in r.iter_content(chunk_size=65536):
                        if chunk:
                            f.write(chunk)
            try:
                os.replace(dest, old)
            except OSError as e:
                raise OSError(f"Could not rename running exe: {e}") from e
            os.replace(tmp, dest)
            print(f"Updated to {tag}. Please relaunch the scoreboard.")
            self.command_signal.execute.emit("_update_installed", tag)
        except Exception as e:
            for path in (tmp,):
                try:
                    os.remove(path)
                except OSError:
                    pass
            self.command_signal.execute.emit("_update_dialog", ("error", str(e), None))

    def _adjust_transparency(self, delta):
        current = self.config['style']['default_transparency']['selected']
        new_val = adjust_transparency(current + delta)
        self.config['style']['default_transparency']['selected'] = new_val
        self.update_background_style()

    def _set_transparency(self, value):
        self.config['style']['default_transparency']['selected'] = adjust_transparency(value)
        self.update_background_style()

    def _set_scale_index(self, index):
        self.current_scale_index = max(0, min(index, len(self.scaling_levels) - 1))
        self.scaling_factor = self.scaling_levels[self.current_scale_index]
        self.config['style']['default_scale']['selected'] = self.current_scale_index
        self.redraw_window()
    
    def mouseMoveEvent(self, event):
        if event.buttons() == Qt.MouseButton.LeftButton:
            new_pos = event.globalPosition().toPoint() - self.drag_position
            if self.snap_to_grid_enabled:
                grid_size = 10
                new_pos.setX(round(new_pos.x() / grid_size) * grid_size)
                new_pos.setY(round(new_pos.y() / grid_size) * grid_size)
            self.move(new_pos)
    
    def wheelEvent(self, event):
        """Scroll to adjust transparency or scale window"""
        delta = event.angleDelta().y()
        right_pressed = QApplication.mouseButtons() & Qt.MouseButton.RightButton
        # Right-click + scroll = scale window (use scale_window for consistent logic)
        if right_pressed:
            if delta > 0:
                self.scale_window("out")
            else:
                self.scale_window("in")
        else:
            # Regular scroll = adjust transparency
            current_trans = self.config['style']['default_transparency']['selected']
            if delta > 0:
                current_trans = min(1.0, current_trans + 0.05)
            else:
                current_trans = max(0.0, current_trans - 0.05)
            current_trans = adjust_transparency(current_trans)
            self.config['style']['default_transparency']['selected'] = current_trans
            self.update_background_style()
    
    def mouseReleaseEvent(self, event):
        """Handle mouse release events"""
        if event.button() == Qt.MouseButton.LeftButton:
            was_dragging = self.dragging
            self.dragging = False
            # If we were dragging, redraw now to catch up with any missed updates
            if was_dragging:
                self.redraw_window()
    
    def mouseDoubleClickEvent(self, event):
        """Handle double-click shortcuts"""
        if event.button() == Qt.MouseButton.LeftButton:
            if not (QApplication.mouseButtons() & Qt.MouseButton.RightButton):
                self.toggle_end_stats()
        elif event.button() == Qt.MouseButton.MiddleButton:
            self.close()
    
    def keyPressEvent(self, event):
        """Handle keyboard shortcuts"""
        key = event.key()
        
        # Arrow keys = move window
        move_distance = 10
        pos = self.pos()
        
        if key == Qt.Key.Key_Left:
            self.move(pos.x() - move_distance, pos.y())
        elif key == Qt.Key.Key_Right:
            self.move(pos.x() + move_distance, pos.y())
        elif key == Qt.Key.Key_Up:
            self.move(pos.x(), pos.y() - move_distance)
        elif key == Qt.Key.Key_Down:
            self.move(pos.x(), pos.y() + move_distance)
        
        # P = toggle score popups
        elif key == Qt.Key.Key_P:
            current = self.config['style']['score_popup_enabled']['selected']
            if current == "enabled":
                self.config['style']['score_popup_enabled']['selected'] = "text only"
                status = "text only"
            elif current == "text only":
                self.config['style']['score_popup_enabled']['selected'] = "disabled"
                status = "disabled"
            else:
                self.config['style']['score_popup_enabled']['selected'] = "enabled"
                status = "enabled"
            print(f"Score popups {status}")
        
        # C = open player manager (control panel)
        elif key == Qt.Key.Key_C:
            self.show_player_manager()

        # Escape = hide window
        elif key == Qt.Key.Key_Escape:
            self.hide()
    
    def closeEvent(self, event):
        """Handle window close event - quit the entire application"""
        self._app_closing = True
        QApplication.quit()
        event.accept()
    
    def show_config_popup(self):
        """Show configuration dialog"""
        # Close previous settings dialog if open
        if self.active_settings_dialog is not None:
            try:
                self.active_settings_dialog.close()
            except:
                pass
        
        # Stop stay-on-top timer while config is open
        self.stay_on_top_timer.stop()
        
        dialog = ConfigDialog(self.config, self)
        self.active_settings_dialog = dialog
        dialog.finished.connect(lambda: self.stay_on_top_timer.start())  # Resume when closed
        dialog.finished.connect(lambda: setattr(self, 'active_settings_dialog', None))  # Clear reference when closed
        
        # Restore saved position or center dialog on first open
        position_valid = False
        if 'settings_dialog_position' in self.config:
            pos = self.config['settings_dialog_position']
            # Check if the position is still within any available screen bounds
            for screen in QApplication.screens():
                screen_geom = screen.geometry()
                # Check if at least part of the dialog would be visible on this screen
                dialog_rect = dialog.frameGeometry()
                dialog_rect.moveTo(pos['x'], pos['y'])
                if screen_geom.intersects(dialog_rect):
                    position_valid = True
                    dialog.move(pos['x'], pos['y'])
                    break
        
        if not position_valid:
            # Center on primary screen if saved position is invalid or doesn't exist
            screen = QApplication.primaryScreen().geometry()
            dialog_size = dialog.size()
            x = (screen.width() - dialog_size.width()) // 2
            y = (screen.height() - dialog_size.height()) // 2
            dialog.move(x, y)
        
        dialog.show()  # Non-modal - show instead of exec

    def transfer_player_name(self, old_name, new_name):
        """Migrate all per-player tracking state from old_name to new_name.
        Called immediately when the player manager renames a player so the next
        sheet refresh doesn't treat the renamed player as a brand-new arrival."""
        def _migrate(src, dst):
            if old_name in src:
                src[dst] = src.pop(old_name)

        _migrate(self.previous_scores, new_name)
        _migrate(self.animated_scores, new_name)
        _migrate(self.target_scores, new_name)
        _migrate(self.score_deltas, new_name)
        _migrate(self.score_deltas_raw, new_name)
        _migrate(self.change_timestamps, new_name)
        _migrate(self.highlight_fade_alpha, new_name)
        _migrate(self.highlight_fade_target, new_name)
        if old_name in self.changed_players:
            self.changed_players.discard(old_name)
            self.changed_players.add(new_name)
        if old_name in self.player_colors:
            self.player_colors[new_name] = self.player_colors.pop(old_name)
        if old_name in self.player_badges:
            self.player_badges[new_name] = self.player_badges.pop(old_name)

    def show_player_manager(self):
        """Open the Player Manager window (non-modal)"""
        if self.active_player_manager is not None:
            try:
                self.active_player_manager.raise_()
                self.active_player_manager.activateWindow()
                return
            except RuntimeError:
                self.active_player_manager = None

        dialog = PlayerManagerDialog(self)
        self.active_player_manager = dialog
        dialog.finished.connect(lambda: setattr(self, 'active_player_manager', None))

        # Restore saved position, or center on screen if none/off-screen
        position_valid = False
        if 'control_panel_position' in self.config:
            pos = self.config['control_panel_position']
            for screen in QApplication.screens():
                dialog_rect = dialog.frameGeometry()
                dialog_rect.moveTo(pos['x'], pos['y'])
                if screen.geometry().intersects(dialog_rect):
                    position_valid = True
                    dialog.move(pos['x'], pos['y'])
                    break
        if not position_valid:
            screen = QApplication.primaryScreen().geometry()
            dialog_size = dialog.sizeHint()
            x = (screen.width() - dialog_size.width()) // 2
            y = (screen.height() - dialog_size.height()) // 2
            dialog.move(x, y)
        dialog.show()

    def show_score_popup(self, player_name, delta):
        """Show animated score change popup"""
        popup_setting = self.config['style']['score_popup_enabled']['selected']
        text_only = (popup_setting == "text only")
        popup = ScorePopup(player_name, delta, self, text_only=text_only)
        popup.show()
    
    def align_left(self):
        """Align scoreboard to top-left corner of screen"""
        screen = QApplication.primaryScreen().geometry()
        use_gap = self.config['style'].get('align_gap', {}).get('selected', True)
        margin = 10 if use_gap else 0
        self.move(margin, margin)
        self.config['style']['default_alignment']['selected'] = 'left'
    
    def align_right(self):
        """Align scoreboard to top-right corner of screen"""
        screen = QApplication.primaryScreen().geometry()
        use_gap = self.config['style'].get('align_gap', {}).get('selected', True)
        margin = 10 if use_gap else 0
        self.move(screen.width() - self.width() - margin, margin)
        self.config['style']['default_alignment']['selected'] = 'right'
    
    def toggle_side(self):
        """Toggle between left and right alignment"""
        current = self.config['style']['default_alignment']['selected']
        if current == 'left':
            self.align_right()
        else:
            self.align_left()
    
    def scale_window(self, direction):
        """Scale window in or out"""
        if direction == "in":
            self.current_scale_index = max(0, self.current_scale_index - 1)
        else:  # "out"
            self.current_scale_index = min(len(self.scaling_levels) - 1, self.current_scale_index + 1)
        
        self.scaling_factor = self.scaling_levels[self.current_scale_index]
        self.config['style']['default_scale']['selected'] = self.current_scale_index
        self.redraw_window()
        # Adjust footer height after scaling
        self._adjust_footer_height()
    
    def toggle_extended_stats(self):
        """Toggle extended stats display"""
        if not self.extended_stats:
            # Entering extended stats - save current position
            self.extended_stats_saved_position = self.pos()
        
        self.extended_stats = not self.extended_stats
        # Clear cached widths so they get recalculated
        self.extended_stats_widths = {}
        self.redraw_window()
        
        if not self.extended_stats and self.extended_stats_saved_position:
            # Exiting extended stats - restore saved position after a brief delay
            def restore_position():
                if self.extended_stats_saved_position:
                    self.move(self.extended_stats_saved_position)
                    self.extended_stats_saved_position = None
            QTimer.singleShot(100, restore_position)
    
    def toggle_end_stats(self):
        """Toggle end mode (maximize view, disable highlights)"""
        if not self.end_toggle:
            # Entering end mode
            self.end_toggle = True
            self.extended_stats = True
            self.sizing_for_end_stats = True
            
            # Hide rules widgets
            self.rules_title.hide()
            self.rules_text_container.hide()
            self.separator.hide()
            
            # Save current position and move off-screen during scaling
            saved_pos = self.pos()
            screen = QApplication.primaryScreen().geometry()
            self.move(screen.width() + 1000, screen.height() + 1000)
            
            # Calculate max allowed size (70% width, 85% height)
            max_width = int(screen.width() * 0.67)
            max_height = int(screen.height() * 0.85)
            
            # Start at smallest and scale up one notch at a time
            best_scale_index = 0
            
            for i in range(len(self.scaling_levels)):
                # Scale up one notch
                self.current_scale_index = i
                self.scaling_factor = self.scaling_levels[i]
                self.redraw_window()
                QApplication.processEvents()
                
                # Check actual window dimensions
                actual_width = self.width()
                actual_height = self.height()
                
                if actual_width <= max_width and actual_height <= max_height:
                    # This scale still fits, save it and try next
                    best_scale_index = i
                else:
                    # Too big, use previous scale
                    break
            
            # Apply best scale
            self.current_scale_index = best_scale_index
            self.scaling_factor = self.scaling_levels[best_scale_index]
            self.redraw_window()
            
            # Move back to original position (centered or previous location)
            self.move(saved_pos)

        else:
            # Exiting end mode
            self.end_toggle = False
            self.extended_stats = False
            
            # Restore default scale
            self.current_scale_index = self.config['style']['default_scale']['selected']
            self.scaling_factor = self.scaling_levels[self.current_scale_index]
            
            # Show rules widgets (separator stays hidden by default)
            self.rules_title.show()
            self.rules_text_container.show()
        
        self.sizing_for_end_stats = False
        self.redraw_window()
        
        # Realign after a brief delay based on configured alignment
        def realign():
            alignment = self.config['style']['default_alignment']['selected']
            if alignment == 'left':
                self.align_left()
            elif alignment == 'right':
                self.align_right()
            else:
                # For 'current', just keep on screen without forcing alignment
                self._keep_on_screen()
        QTimer.singleShot(500, realign)
    
    def execute_command(self, command, data=None):
        """Execute a command on the main thread (called via signal)"""
        if command == "hide":
            self.display_toggle(True)
        elif command == "show":
            self.display_toggle(False)
        elif command == "toggle":
            self.display_toggle(self.isVisible())
        elif command == "to_back":
            self.lower()
        elif command == "align":
            self.toggle_side()
        elif command == "extend":
            self.toggle_extended_stats()
        elif command == "shrink":
            self.scale_window("in")
        elif command == "grow":
            self.scale_window("out")
        elif command == "end":
            self.toggle_end_stats()
        elif command == "align_left":
            self.align_left()
        elif command == "align_right":
            self.align_right()
        elif command == "set_rules":
            self.set_rules(data)
        elif command == "set_colors":
            if data and len(data) == 2:
                self.set_colors(data[0], data[1])
        elif command == "set_title":
            self.set_window_title(data)
        elif command == "write_score":
            # data is (player_name, delta) — run in background thread to avoid blocking UI
            if data and len(data) == 2:
                player_name, delta = data
                threading.Thread(target=self.write_score_to_sheet, args=(player_name, delta), daemon=True).start()
        elif command == "set_score":
            if data and len(data) == 2:
                player_name, score = data
                threading.Thread(target=self.set_absolute_score_on_sheet, args=(player_name, score), daemon=True).start()
        elif command == "remove_player":
            if data:
                threading.Thread(target=self.remove_player_from_sheet, args=(data,), daemon=True).start()
        elif command == "set_team":
            if data and len(data) == 2:
                threading.Thread(target=self.set_team_on_sheet, args=(data[0], data[1]), daemon=True).start()
        elif command == "get_team_names":
            threading.Thread(target=self._write_team_names_file, daemon=True).start()
        elif command == "refresh_player_names":
            self.refresh_leaderboard_names()
        elif command == "rename_player":
            if data and len(data) == 2:
                threading.Thread(target=self.rename_player_on_sheet, args=(data[0], data[1]), daemon=True).start()
        elif command == "clear_all":
            threading.Thread(target=self.remove_all_players_from_sheet, daemon=True).start()
        elif command == "archive":
            host = str(data).strip() if isinstance(data, str) else ""
            if not host:
                host = str(self.config['style'].get('archive_host_name', {}).get('selected', '')).strip()
            threading.Thread(target=self.archive_current_session, args=(host,), daemon=True).start()
        elif command == "set_submitted":
            if data:
                self.submitted_names.add(data)
                self.redraw_window()
        elif command == "set_served":
            if data:
                self.served_names.add(data)
                self.redraw_window()
        elif command == "set_buzz_order":
            if data and len(data) == 2:
                self.buzz_order[data[0]] = data[1]
                self.redraw_window()
        elif command == "clear_buzz_order":
            self.buzz_order.clear()
            self.submitted_names.clear()
            self.served_names.clear()
            self.redraw_window()
        elif command == "clear_submitted":
            self.submitted_names.clear()
            self.served_names.clear()
            self.buzz_order.clear()
            self.redraw_window()
        elif command == "clear_served":
            self.submitted_names.clear()
            self.served_names.clear()
            self.redraw_window()
        elif command == "set_skip_grant":
            self.skip_granted_name = data or ''
            self.redraw_window()
        elif command == "clear_skip_grant":
            self.skip_granted_name = ''
            self.redraw_window()
        elif command == "set_player_badge":
            if data and len(data) == 5:
                player_name, key, text, priority, crossed_out = data
                if player_name and key and text:
                    self.player_badges.setdefault(player_name, {})[key] = {
                        "text": str(text)[:8],
                        "priority": priority,
                        "crossed_out": bool(crossed_out),
                    }
                    self.redraw_window()
        elif command == "clear_player_badge":
            player_name, key = data if data and len(data) == 2 else ('', '')
            if player_name and key:
                badges = self.player_badges.get(player_name, {})
                badges.pop(key, None)
                if not badges:
                    self.player_badges.pop(player_name, None)
            elif player_name:
                self.player_badges.pop(player_name, None)
            elif key:
                for name in list(self.player_badges):
                    self.player_badges[name].pop(key, None)
                    if not self.player_badges[name]:
                        del self.player_badges[name]
            else:
                self.player_badges.clear()
            self.redraw_window()
        elif command == "set_buzzer_lock":
            if data:
                self.buzzer_locked_names.add(data)
                self.redraw_window()
        elif command == "clear_buzzer_lock":
            if data:
                self.buzzer_locked_names.discard(data)
                self.redraw_window()
        elif command == "clear_buzzer_locks":
            self.buzzer_locked_names.clear()
            self.redraw_window()
        elif command == "transfer_player_name":
            if data and len(data) == 2:
                self.transfer_player_name(data[0], data[1])
        elif command == "manager":
            self.show_player_manager()
        elif command == "check_update":
            self.check_for_update(silent_if_current=False)
        elif command == "_update_dialog":
            kind, tag, url, body = data
            if kind == "up_to_date":
                self._show_up_to_date_dialog(tag)
            elif kind == "available":
                is_startup = getattr(self, '_update_check_was_silent', False)
                self._prompt_install_update(tag, url, body, is_startup=is_startup)
            elif kind == "error":
                self._show_update_error(tag)
        elif command == "_update_installed":
            from PyQt6.QtWidgets import QMessageBox
            QMessageBox.information(
                self, "Scoreboard Updated",
                f"Updated to version {data}!\n\nThe scoreboard will now close.\nPlease relaunch it.",
            )
            QApplication.quit()
        elif command == "quit":
            QApplication.quit()
        elif command == "spawn_emoji":
            if data:
                self._enqueue_emoji_popup(*data)
    
    def display_toggle(self, hide):
        """Show or hide the scoreboard"""
        self.hide_scoreboard = hide
        if hide:
            self.stay_on_top_timer.stop()
            self.hide()
        else:
            self.show()
            self.raise_()
            self.activateWindow()
            self.stay_on_top_timer.start()
    
    def set_rules(self, rules):
        """Update rules text"""
        if self.cached_data and len(self.cached_data) > 0:
            self.cached_data[0] = [rules]
            # Don't update last_cached_rules so manual override is preserved
            # until sheet rules actually change
            self.redraw_window()
    
    def set_colors(self, bg_color, text_color):
        """Update background and text colors"""
        self.config['style']['background_color']['selected'] = bg_color
        self.config['style']['text_color']['selected'] = text_color
        self.update_background_style()
        self.redraw_window()
    
    def set_window_title(self, title):
        """Update window title (shows in taskbar)"""
        self.setWindowTitle(title)
    
    def toggle_global_shortcuts(self):
        """Toggle global keyboard shortcuts on/off"""
        self.global_shortcuts_enabled = not self.global_shortcuts_enabled
        status = "enabled" if self.global_shortcuts_enabled else "disabled"
        print(f"Global keyboard shortcuts {status}")
    
    def _adjust_footer_height(self):
        """Adjust footer height based on content"""
        if self.footer_widget:
            doc_height = self.footer_widget.document().size().height()
            margin = 1
            new_height = int(doc_height + margin)
            min_height = 1
            self.footer_widget.setFixedHeight(max(new_height, min_height))
            # Adjust window size after footer changes
            QTimer.singleShot(0, self._resize_to_contents)


# ========== CONFIG DIALOG ==========

class CollapsibleSection(QWidget):
    """A titled section widget that can be collapsed and expanded."""

    def __init__(self, title, collapsed=False, parent=None):
        super().__init__(parent)
        self._title = title
        vbox = QVBoxLayout(self)
        vbox.setContentsMargins(0, 2, 0, 2)
        vbox.setSpacing(0)

        self._btn = QPushButton(("▶  " if collapsed else "▼  ") + title)
        self._btn.setCheckable(True)
        self._btn.setChecked(not collapsed)
        self._btn.setStyleSheet(
            "QPushButton{text-align:left;padding:4px 6px;font-weight:bold;"
            "border:none;border-bottom:1px solid palette(mid)}"
            "QPushButton:hover{background-color:palette(midlight)}"
        )
        self._btn.clicked.connect(self._toggle)
        vbox.addWidget(self._btn)

        self._body = QWidget()
        self.grid = QGridLayout(self._body)
        self.grid.setContentsMargins(8, 4, 4, 8)
        self.grid.setHorizontalSpacing(8)
        self.grid.setVerticalSpacing(4)
        self.grid.setColumnMinimumWidth(0, 140)
        self._body.setVisible(not collapsed)
        vbox.addWidget(self._body)

        self.row = 0

    def _toggle(self, checked):
        self._body.setVisible(checked)
        self._btn.setText(("▼  " if checked else "▶  ") + self._title)


class ConfigDialog(QDialog):
    """Configuration popup dialog"""

    def __init__(self, config, parent=None):
        super().__init__(None)
        self.setWindowFlags(
            Qt.WindowType.Window |
            Qt.WindowType.WindowCloseButtonHint |
            Qt.WindowType.WindowMinimizeButtonHint
        )
        self.parent_window = parent
        self.config = config.copy()
        rules_font = self.config['style'].get('rules_font', {}).get('selected', 'Arial')
        score_font = self.config['style'].get('score_font', {}).get('selected', 'Consolas')
        self.font_sync_enabled = (rules_font == score_font)
        self.combos = {}
        self.init_ui()
    
    # ─── low-level helpers ──────────────────────────────────────────────────

    @staticmethod
    def _hbox(*widgets):
        lay = QHBoxLayout()
        lay.setContentsMargins(0, 0, 0, 0)
        lay.setSpacing(4)
        for w in widgets:
            lay.addWidget(w)
        return lay

    def _raw_slider(self, mn, mx, val, tick, step):
        s = QSlider(Qt.Orientation.Horizontal)
        s.setMinimum(mn)
        s.setMaximum(mx)
        s.setValue(int(val))
        s.setTickInterval(tick)
        s.setSingleStep(step)
        s.setTickPosition(QSlider.TickPosition.TicksBelow)
        return s

    def _slider_widget(self, slider, value_lbl):
        w = QWidget()
        h = QHBoxLayout(w)
        h.setContentsMargins(0, 0, 0, 0)
        h.addWidget(slider)
        h.addWidget(value_lbl)
        return w

    def _sync_label_tooltips(self, grid):
        """Copy each content widget's tooltip onto the QLabel in column 0 of the same row."""
        def _find_tip(item):
            if item is None:
                return ''
            w = item.widget()
            if w is not None:
                tip = w.toolTip()
                if tip:
                    return tip
                lay = w.layout()
                if lay is not None:
                    for i in range(lay.count()):
                        t = _find_tip(lay.itemAt(i))
                        if t:
                            return t
            lay = item.layout()
            if lay is not None:
                for i in range(lay.count()):
                    t = _find_tip(lay.itemAt(i))
                    if t:
                        return t
            return ''

        for row in range(grid.rowCount()):
            label_item = grid.itemAtPosition(row, 0)
            content_item = grid.itemAtPosition(row, 1)
            if label_item is None or content_item is None:
                continue
            label_widget = label_item.widget()
            if not isinstance(label_widget, QLabel):
                continue
            tip = _find_tip(content_item)
            if tip:
                label_widget.setToolTip(tip)

    def _time_input(self, ms_value):
        """Return (layout, QLineEdit) for a time value stored as ms, edited as seconds."""
        try:
            secs = float(ms_value) / 1000.0
        except Exception:
            secs = 0.5
        inp = QLineEdit(f"{secs:.1f}")
        inp.setFixedWidth(56)
        inp.setFixedHeight(24)
        inp.setAlignment(Qt.AlignmentFlag.AlignCenter)

        def make_btn(label, width):
            b = QPushButton(label)
            b.setFixedWidth(width)
            b.setFixedHeight(24)
            b.setAutoDefault(False)
            b.setDefault(False)
            return b

        def make_change(delta, field=inp):
            def _change():
                try:
                    v = float(field.text())
                except Exception:
                    v = 0.5
                field.setText(f"{max(0.0, round((v + delta) * 10) / 10.0):.1f}")
            return _change

        m10 = make_btn("-10", 40); m1 = make_btn("-1", 36); m = make_btn("-", 28)
        p = make_btn("+", 28); p1 = make_btn("+1", 36); p10 = make_btn("+10", 40)
        m10.clicked.connect(make_change(-10.0))
        m1.clicked.connect(make_change(-1.0))
        m.clicked.connect(make_change(-0.1))
        p.clicked.connect(make_change(0.1))
        p1.clicked.connect(make_change(1.0))
        p10.clicked.connect(make_change(10.0))

        lay = QHBoxLayout()
        lay.setContentsMargins(0, 0, 0, 0)
        lay.setSpacing(0)
        for w in [m10, m1, m, inp, p, p1, p10]:
            lay.addWidget(w)
        return lay, inp

    def _all_fonts(self):
        opts = self.config['style'].get('font_options', {}).get('options', [])
        seen = set(DEFAULT_FONTS)
        merged = list(DEFAULT_FONTS)
        for f in opts:
            if f not in seen:
                seen.add(f)
                merged.append(f)
        merged.sort()
        return merged

    def _font_combo(self, key):
        combo = QComboBox()
        combo.setFocusPolicy(Qt.FocusPolicy.StrongFocus)
        for f in self._all_fonts():
            combo.addItem(f)
        combo.setCurrentText(str(self.config['style'].get(key, {}).get('selected', '')))
        return combo

    def _add_bool_row(self, sec, specs, tt=None, per_row=3):
        """Add boolean checkboxes (per_row-per-row) into a section grid."""
        cfg = self.config['style']
        col = 0
        row_lay = None
        for key, label_text in specs:
            val = cfg.get(key, {}).get('selected', None)
            if not isinstance(val, bool):
                continue
            cb = QCheckBox(label_text)
            cb.setChecked(val)
            if tt:
                cb.setToolTip(tt.get(key, ''))
            def make_handler(k):
                def handler(state):
                    v = bool(state)
                    self.config['style'][k]['selected'] = v
                    if self.parent_window:
                        self.parent_window.config['style'][k]['selected'] = v
                        self.parent_window.redraw_window()
                return handler
            cb.stateChanged.connect(make_handler(key))
            self.combos[key] = cb
            if col == 0:
                row_lay = QHBoxLayout()
                row_lay.setContentsMargins(0, 0, 0, 0)
                row_lay.setSpacing(16)
                row_lay.addWidget(cb)
                col = 1
            elif col < per_row:
                row_lay.addWidget(cb)
                col += 1
            if col == per_row:
                row_lay.addStretch()
                sec.grid.addLayout(row_lay, sec.row, 0, 1, 2)
                sec.row += 1
                col = 0
                row_lay = None
        if col > 0 and row_lay is not None:
            row_lay.addStretch()
            sec.grid.addLayout(row_lay, sec.row, 0, 1, 2)
            sec.row += 1

    # ─── section builders ───────────────────────────────────────────────────

    def _build_window_section(self, sec, tt):
        cfg = self.config['style']

        # Alignment
        align_combo = QComboBox()
        align_combo.setFocusPolicy(Qt.FocusPolicy.StrongFocus)
        for a in ("left", "right", "current"):
            align_combo.addItem(a)
        align_combo.setCurrentText(str(cfg.get('default_alignment', {}).get('selected', 'left')))
        align_combo.setToolTip(tt.get('default_alignment', ''))
        sec.grid.addWidget(QLabel("Alignment:"), sec.row, 0)
        sec.grid.addWidget(align_combo, sec.row, 1)
        sec.row += 1
        self.combos['default_alignment'] = align_combo

        # Scale
        scaling_levels = getattr(self.parent_window, 'scaling_levels',
            [0.6, 0.7, 0.8, 0.9, 1.0, 1.1, 1.2, 1.3, 1.4, 1.5, 1.6, 1.7,
             1.8, 1.9, 2.0, 2.1, 2.2, 2.3, 2.4, 2.5, 2.6, 2.7, 2.8, 2.9, 3.0])
        scale_val = int(cfg.get('default_scale', {}).get('selected', 4))
        scale_lbl = QLabel(str(scale_val))
        scale_lbl.setFixedWidth(40)
        scale_sl = self._raw_slider(0, len(scaling_levels) - 1, scale_val, 1, 1)
        scale_sl.setToolTip(tt.get('default_scale', ''))
        def on_scale(v, lbl=scale_lbl):
            lbl.setText(str(v))
            if self.parent_window:
                self.parent_window.current_scale_index = v
                self.parent_window.scaling_factor = self.parent_window.scaling_levels[v]
                self.parent_window.config['style']['default_scale']['selected'] = v
                self.parent_window.redraw_window()
        scale_sl.valueChanged.connect(on_scale)
        sec.grid.addWidget(QLabel("Scale:"), sec.row, 0)
        sec.grid.addWidget(self._slider_widget(scale_sl, scale_lbl), sec.row, 1)
        sec.row += 1
        self.combos['default_scale'] = scale_sl
        self._scale_slider = scale_sl  # referenced by control panel section for sync

        # Transparency
        trans_raw = float(cfg.get('default_transparency', {}).get('selected', 0.9))
        trans_lbl = QLabel(f"{trans_raw:.2f}")
        trans_lbl.setFixedWidth(40)
        trans_sl = self._raw_slider(0, 100, int(trans_raw * 100), 5, 1)
        trans_sl.setToolTip(tt.get('default_transparency', ''))
        def on_trans(v, lbl=trans_lbl):
            lbl.setText(f"{v / 100:.2f}")
            if self.parent_window:
                new_alpha = adjust_transparency(round(v / 100, 2))
                self.parent_window.config['style']['default_transparency']['selected'] = new_alpha
                self.parent_window.update_background_style()
        trans_sl.valueChanged.connect(on_trans)
        sec.grid.addWidget(QLabel("Transparency:"), sec.row, 0)
        sec.grid.addWidget(self._slider_widget(trans_sl, trans_lbl), sec.row, 1)
        sec.row += 1
        self.combos['default_transparency'] = trans_sl

        # Row spacing
        rs_val = int(cfg.get('row_spacing', {}).get('selected', 2))
        rs_lbl = QLabel(f"{rs_val}px")
        rs_lbl.setFixedWidth(40)
        rs_sl = self._raw_slider(0, 20, rs_val, 5, 1)
        rs_sl.setToolTip(tt.get('row_spacing', ''))
        def on_row_sp(v, lbl=rs_lbl):
            lbl.setText(f"{v}px")
            if self.parent_window:
                self.parent_window.config['style']['row_spacing']['selected'] = v
                self.parent_window.score_grid.setVerticalSpacing(v)
        rs_sl.valueChanged.connect(on_row_sp)
        sec.grid.addWidget(QLabel("Row Spacing:"), sec.row, 0)
        sec.grid.addWidget(self._slider_widget(rs_sl, rs_lbl), sec.row, 1)
        sec.row += 1
        self.combos['row_spacing'] = rs_sl

        # Column spacing
        cs_val = int(cfg.get('column_spacing', {}).get('selected', 10))
        cs_lbl = QLabel(f"{cs_val}px")
        cs_lbl.setFixedWidth(40)
        cs_sl = self._raw_slider(0, 50, cs_val, 10, 1)
        cs_sl.setToolTip(tt.get('column_spacing', ''))
        def on_col_sp(v, lbl=cs_lbl):
            lbl.setText(f"{v}px")
            if self.parent_window:
                self.parent_window.config['style']['column_spacing']['selected'] = v
                self.parent_window.score_grid.setHorizontalSpacing(v)
        cs_sl.valueChanged.connect(on_col_sp)
        sec.grid.addWidget(QLabel("Col Spacing:"), sec.row, 0)
        sec.grid.addWidget(self._slider_widget(cs_sl, cs_lbl), sec.row, 1)
        sec.row += 1
        self.combos['column_spacing'] = cs_sl

        # Minimum scoreboard width slider
        mw_val = int(self.config['style'].get('scoreboard_min_width', {}).get('selected', 200))
        mw_lbl = QLabel(f"{mw_val}px")
        mw_lbl.setFixedWidth(45)
        mw_sl = self._raw_slider(50, 800, mw_val, 50, 10)
        mw_sl.setToolTip("Minimum scoreboard width in base pixels (scaled by the Scale setting). "
                         "Rules can still expand the window wider than this.")
        def on_min_w(v, lbl=mw_lbl):
            lbl.setText(f"{v}px")
            if self.parent_window:
                self.parent_window.config['style']['scoreboard_min_width']['selected'] = v
                self.parent_window.redraw_window()
        mw_sl.valueChanged.connect(on_min_w)
        sec.grid.addWidget(QLabel("Min Width:"), sec.row, 0)
        sec.grid.addWidget(self._slider_widget(mw_sl, mw_lbl), sec.row, 1)
        sec.row += 1
        self.combos['scoreboard_min_width'] = mw_sl

        self._add_bool_row(sec, [
            ('align_gap',            'Align Gap'),
            ('keep_on_screen',       'Keep On Screen'),
            ('snap_to_grid',         'Snap to Grid'),
            ('footer_notes_enabled', 'Footer Notes'),
            ('auto_format_rules', 'Auto-Format Rules')
        ], tt)

    def _build_display_section(self, sec, tt):
        pass  # checkboxes moved to window and highlights sections

    def _build_colors_section(self, sec, tt):
        cfg = self.config['style']

        # Background color
        if 'options' not in cfg.get('background_color', {}):
            cfg.setdefault('background_color', {})['options'] = [
                cfg.get('background_color', {}).get('selected', 'black')
            ]
        bg_combo = QComboBox()
        bg_combo.setFocusPolicy(Qt.FocusPolicy.StrongFocus)
        for opt in cfg['background_color']['options']:
            bg_combo.addItem(str(opt))
        bg_combo.setCurrentText(str(cfg['background_color'].get('selected', 'black')))
        bg_combo.setToolTip(tt.get('background_color', ''))
        add_bg = QPushButton("+"); add_bg.setFixedWidth(30)
        rm_bg  = QPushButton("x"); rm_bg.setFixedWidth(30)
        add_bg.clicked.connect(lambda: self.add_color_option('background_color', bg_combo))
        rm_bg.clicked.connect(lambda:  self.remove_color_option('background_color', bg_combo))
        sec.grid.addWidget(QLabel("Background:"), sec.row, 0)
        sec.grid.addLayout(self._hbox(bg_combo, add_bg, rm_bg), sec.row, 1)
        sec.row += 1
        self.combos['background_color'] = bg_combo

        # Text color (mirrors background options)
        tc_combo = QComboBox()
        tc_combo.setFocusPolicy(Qt.FocusPolicy.StrongFocus)
        for opt in cfg['background_color']['options']:
            tc_combo.addItem(str(opt))
        tc_combo.setCurrentText(str(cfg.get('text_color', {}).get('selected', 'white')))
        tc_combo.setToolTip(tt.get('text_color', ''))
        sec.grid.addWidget(QLabel("Text Color:"), sec.row, 0)
        sec.grid.addWidget(tc_combo, sec.row, 1)
        sec.row += 1
        self.combos['text_color'] = tc_combo

    def _build_outline_section(self, sec, tt):
        cfg = self.config['style']

        # Outline thickness
        ot_val = int(cfg.get('outline_thickness', {}).get('selected', 2))
        ot_lbl = QLabel(f"{ot_val}px")
        ot_lbl.setFixedWidth(40)
        ot_sl = self._raw_slider(0, 10, ot_val, 1, 1)
        ot_sl.setToolTip(tt.get('outline_thickness', ''))
        def on_outline(v, lbl=ot_lbl):
            lbl.setText(f"{v}px")
            if self.parent_window:
                self.parent_window.config['style']['outline_thickness']['selected'] = v
                self.parent_window.update_label_outlines()
        ot_sl.valueChanged.connect(on_outline)
        sec.grid.addWidget(QLabel("Outline:"), sec.row, 0)
        sec.grid.addWidget(self._slider_widget(ot_sl, ot_lbl), sec.row, 1)
        sec.row += 1
        self.combos['outline_thickness'] = ot_sl

    def _build_rules_section(self, sec, tt):
        cfg = self.config['style']

        # rules_font with add/remove buttons
        rf_combo = self._font_combo('rules_font')
        rf_combo.setToolTip(tt.get('rules_font', ''))
        add_f = QPushButton("+"); add_f.setFixedWidth(30)
        rm_f  = QPushButton("x"); rm_f.setFixedWidth(30)

        def add_font():
            font_name, ok = QInputDialog.getText(self, "Add Font", "Enter font name:")
            if ok and font_name.strip():
                font_name = font_name.strip()
                if font_name not in QFontDatabase.families():
                    QMessageBox.warning(self, "Font Not Found",
                        f"'{font_name}' is not installed or not available on this system.")
                    return
                if 'font_options' not in cfg:
                    cfg['font_options'] = {"options": DEFAULT_FONTS.copy(), "selected": "Arial"}
                if font_name not in cfg['font_options']['options']:
                    cfg['font_options']['options'].append(font_name)
                    cfg['font_options']['options'].sort()
                    for k in ('rules_font', 'score_font'):
                        c = self.combos.get(k)
                        if c:
                            c.addItem(font_name)

        def rm_font():
            name = rf_combo.currentText()
            opts = cfg.get('font_options', {}).get('options', [])
            if name in opts and len(opts) > 1:
                opts.remove(name)
                for k in ('rules_font', 'score_font'):
                    c = self.combos.get(k)
                    if c:
                        idx = c.findText(name)
                        if idx >= 0:
                            c.removeItem(idx)

        add_f.clicked.connect(add_font)
        rm_f.clicked.connect(rm_font)

        def on_rules_font_change(text):
            if self.font_sync_enabled:
                sc = self.combos.get('score_font')
                if sc:
                    sc.blockSignals(True)
                    sc.setCurrentText(text)
                    sc.blockSignals(False)
        rf_combo.currentTextChanged.connect(on_rules_font_change)

        sec.grid.addWidget(QLabel("Rules Font:"), sec.row, 0)
        sec.grid.addLayout(self._hbox(rf_combo, add_f, rm_f), sec.row, 1)
        sec.row += 1
        self.combos['rules_font'] = rf_combo

        # rules_scale
        rsc_val = int(cfg.get('rules_scale', {}).get('selected', 100))
        rsc_lbl = QLabel(f"{rsc_val}%")
        rsc_lbl.setFixedWidth(40)
        rsc_sl = self._raw_slider(50, 200, rsc_val, 25, 5)
        def on_rules_scale(v, lbl=rsc_lbl):
            lbl.setText(f"{v}%")
            if self.parent_window:
                self.parent_window.config['style']['rules_scale']['selected'] = v
                self.parent_window.redraw_window()
        rsc_sl.valueChanged.connect(on_rules_scale)
        sec.grid.addWidget(QLabel("Rules Scale:"), sec.row, 0)
        sec.grid.addWidget(self._slider_widget(rsc_sl, rsc_lbl), sec.row, 1)
        sec.row += 1
        self.combos['rules_scale'] = rsc_sl

        self._add_bool_row(sec, [
            ('header_bold',       'Bold Headers'),
            ('header_underline',  'Underline Headers'),
            ('center_headers',    'Center Headers'),
        ], tt)

    def _build_scores_section(self, sec, tt):
        cfg = self.config['style']

        # score_font with sync button
        sf_combo = self._font_combo('score_font')
        sf_combo.setToolTip(tt.get('score_font', ''))
        sync_btn = QPushButton("🔗" if self.font_sync_enabled else "🔓")
        sync_btn.setToolTip("Toggle syncing between Rules Font and Score Font")
        sync_btn.setCheckable(True)
        sync_btn.setChecked(self.font_sync_enabled)
        sync_btn.setFixedWidth(35)

        def toggle_font_sync():
            self.font_sync_enabled = sync_btn.isChecked()
            sync_btn.setText("🔗" if self.font_sync_enabled else "🔓")
            if self.font_sync_enabled:
                rc = self.combos.get('rules_font')
                sc = self.combos.get('score_font')
                if rc and sc:
                    rc.blockSignals(True)
                    rc.setCurrentText(sc.currentText())
                    rc.blockSignals(False)
        sync_btn.clicked.connect(toggle_font_sync)
        self.font_sync_btn = sync_btn

        def on_score_font_change(text):
            if self.font_sync_enabled:
                rc = self.combos.get('rules_font')
                if rc:
                    rc.blockSignals(True)
                    rc.setCurrentText(text)
                    rc.blockSignals(False)
        sf_combo.currentTextChanged.connect(on_score_font_change)

        sec.grid.addWidget(QLabel("Score Font:"), sec.row, 0)
        sec.grid.addLayout(self._hbox(sf_combo, sync_btn), sec.row, 1)
        sec.row += 1
        self.combos['score_font'] = sf_combo

        # score_scale
        ssc_val = int(cfg.get('score_scale', {}).get('selected', 100))
        ssc_lbl = QLabel(f"{ssc_val}%")
        ssc_lbl.setFixedWidth(40)
        ssc_sl = self._raw_slider(50, 200, ssc_val, 25, 5)
        def on_score_scale(v, lbl=ssc_lbl):
            lbl.setText(f"{v}%")
            if self.parent_window:
                self.parent_window.config['style']['score_scale']['selected'] = v
                self.parent_window.redraw_window()
        ssc_sl.valueChanged.connect(on_score_scale)
        sec.grid.addWidget(QLabel("Score Scale:"), sec.row, 0)
        sec.grid.addWidget(self._slider_widget(ssc_sl, ssc_lbl), sec.row, 1)
        sec.row += 1
        self.combos['score_scale'] = ssc_sl

    def _build_highlights_section(self, sec, tt):
        cfg = self.config['style']

        self._add_bool_row(sec, [
            ('decimal_display',        'Decimal Display'),
            ('hide_zero_scores',       'Hide 0 Scores'),
            ('text_bold',              'Bold Scores'),
            ('show_score_changes',     'Show Score Changes'),
            ('highlight_player_colors','Player Colors'),
        ], tt)
        self._add_bool_row(sec, [
            ('team_headers_enabled',   'Team Headers'),
            ('no_team_enabled',        'No Team'),
            ('team_totals_enabled',    'Team Totals'),
        ], tt)

        # Intensity slider with live preview
        hi_val = int(cfg.get('highlight_intensity', {}).get('selected', 50))
        hi_lbl = QLabel(str(hi_val))
        hi_lbl.setFixedWidth(40)
        hi_sl = self._raw_slider(0, 100, hi_val, 5, 1)
        hi_sl.setToolTip(tt.get('highlight_intensity', ''))

        def on_intensity(v, lbl=hi_lbl):
            lbl.setText(str(v))
            parent = self.parent_window
            if parent:
                parent.config['style']['highlight_intensity']['selected'] = v
                test_name = "Test Highlight"
                if not hasattr(self, '_test_highlight_timer'):
                    self._test_highlight_timer = QTimer(self)
                    self._test_highlight_timer.setSingleShot(True)
                timer = self._test_highlight_timer
                if not hasattr(self, '_test_highlight_state') or not timer.isActive():
                    self._test_highlight_state = (
                        set(parent.changed_players),
                        dict(parent.score_deltas),
                        list(parent.cached_data) if hasattr(parent, 'cached_data') else None
                    )
                orig_changed, orig_deltas, orig_cached = self._test_highlight_state
                parent.changed_players.add(test_name)
                parent.score_deltas[test_name] = "1"
                if hasattr(parent, 'cached_data') and parent.cached_data and len(parent.cached_data) > 1:
                    headers = parent.cached_data[1]
                    if not any(row[1] == test_name for row in parent.cached_data[2:]):
                        parent.cached_data.insert(2, ["1", test_name] + [""] * (len(headers) - 2))
                parent.redraw_window()
                def remove_test():
                    parent.changed_players = set(orig_changed)
                    parent.score_deltas = dict(orig_deltas)
                    if orig_cached is not None:
                        parent.cached_data = list(orig_cached)
                    parent.redraw_window()
                try:
                    timer.timeout.disconnect()
                except Exception:
                    pass
                timer.stop()
                timer.timeout.connect(remove_test)
                timer.start(2000)

        hi_sl.valueChanged.connect(on_intensity)
        sec.grid.addWidget(QLabel("Intensity:"), sec.row, 0)
        sec.grid.addWidget(self._slider_widget(hi_sl, hi_lbl), sec.row, 1)
        sec.row += 1
        self.combos['highlight_intensity'] = hi_sl

        # Highlight time
        ht_lay, ht_inp = self._time_input(cfg.get('highlight_time', {}).get('selected', 20000))
        ht_inp.setToolTip(tt.get('highlight_time', ''))
        sec.grid.addWidget(QLabel("Highlight Time:"), sec.row, 0)
        sec.grid.addLayout(ht_lay, sec.row, 1)
        sec.row += 1
        self.combos['highlight_time'] = ht_inp

    def _build_control_panel_section(self, sec, tt):
        # Toggle: open the Control Panel on startup
        open_on_startup = bool(self.config['style'].get('control_panel_open', {}).get('selected', False))
        cp_open_cb = QCheckBox("Open Control Panel on Startup")
        cp_open_cb.setChecked(open_on_startup)
        cp_open_cb.setToolTip("When checked, the Control Panel window will open automatically on startup.")
        self.combos['control_panel_open'] = cp_open_cb
        def on_cp_toggle(state):
            val = bool(state)
            self.config['style']['control_panel_open']['selected'] = val
            if self.parent_window:
                self.parent_window.config['style']['control_panel_open']['selected'] = val
                self.parent_window.save_config()
        cp_open_cb.stateChanged.connect(on_cp_toggle)
        cp_top_cb = QCheckBox("Keep Panel On Top")
        cp_top_cb.setChecked(bool(self.config['style'].get('control_panel_on_top', {}).get('selected', False)))
        cp_top_cb.setToolTip("Keep the Scoreboard Control Panel above other windows.")
        self.combos['control_panel_on_top'] = cp_top_cb

        cp_row = QHBoxLayout()
        cp_row.setSpacing(12)
        cp_row.addWidget(cp_open_cb)
        cp_row.addWidget(cp_top_cb)
        cp_row.addStretch()
        sec.grid.addLayout(cp_row, sec.row, 0, 1, 2)
        sec.row += 1

        # Player sort order (mirrors the sort control in the Control Panel header)
        sort_combo = QComboBox()
        sort_combo.setFocusPolicy(Qt.FocusPolicy.StrongFocus)
        for mode, code, label in PlayerManagerDialog._SORT_MODES:
            sort_combo.addItem(f"{code}  —  {label}", mode)
        cur_sort = self.config['style'].get('player_sort', {}).get('selected', 'points')
        sidx = sort_combo.findData(cur_sort)
        if sidx >= 0:
            sort_combo.setCurrentIndex(sidx)
        sort_combo.setToolTip(tt.get('player_sort', ''))

        def on_sort_change(_idx):
            mode = sort_combo.currentData()
            self.config['style'].setdefault('player_sort', {'selected': 'added'})['selected'] = mode
            if self.parent_window:
                self.parent_window.config['style'].setdefault('player_sort', {'selected': 'added'})['selected'] = mode
                mgr = self.parent_window.active_player_manager
                if mgr:
                    try:
                        mgr._update_sort_button()
                        mgr._refresh_players()
                    except (RuntimeError, AttributeError):
                        pass
        sort_combo.currentIndexChanged.connect(on_sort_change)
        self.combos['player_sort'] = sort_combo
        sec.grid.addWidget(QLabel("Sort Players:"), sec.row, 0)
        sec.grid.addWidget(sort_combo, sec.row, 1)
        sec.row += 1

        # Delta buttons — comma-separated list of values
        delta_val = self.config['style'].get('delta_buttons', {}).get('selected', '-1,+1,+2,+3')
        delta_edit = QLineEdit(str(delta_val))
        delta_edit.setToolTip(tt.get('delta_buttons', ''))
        self.combos['delta_buttons'] = delta_edit
        sec.grid.addWidget(QLabel("Delta Buttons:"), sec.row, 0)
        sec.grid.addWidget(delta_edit, sec.row, 1)
        sec.row += 1

        # Archive host name (used by ARCHIVE button in the control panel)
        archive_host_val = self.config['style'].get('archive_host_name', {}).get('selected', '')
        archive_host_edit = QLineEdit(str(archive_host_val))
        archive_host_edit.setToolTip(tt.get('archive_host_name', ''))
        self.combos['archive_host_name'] = archive_host_edit
        sec.grid.addWidget(QLabel("Archive Host:"), sec.row, 0)
        sec.grid.addWidget(archive_host_edit, sec.row, 1)
        sec.row += 1

        # Scale slider — controls overall size of everything in the Control Panel (50–200%)
        cp_pct = int(self.config['style'].get('control_panel_scale', {}).get('selected', 100))
        cp_scale_lbl = QLabel(f"{cp_pct}%")
        cp_scale_lbl.setFixedWidth(45)
        cp_scale_sl = self._raw_slider(50, 200, cp_pct, 25, 5)
        cp_scale_sl.setToolTip("Scale of everything inside the Scoreboard Control Panel window (50–200%).")
        def on_cp_scale(v, lbl=cp_scale_lbl):
            lbl.setText(f"{v}%")
            self.config['style']['control_panel_scale']['selected'] = v
            if self.parent_window:
                self.parent_window.config['style']['control_panel_scale']['selected'] = v
            mgr = self.parent_window.active_player_manager if self.parent_window else None
            if mgr:
                try:
                    mgr.refresh_delta_buttons()
                except RuntimeError:
                    pass
        cp_scale_sl.valueChanged.connect(on_cp_scale)
        self.combos['control_panel_scale'] = cp_scale_sl
        sec.grid.addWidget(QLabel("Scale:"), sec.row, 0)
        sec.grid.addWidget(self._slider_widget(cp_scale_sl, cp_scale_lbl), sec.row, 1)
        sec.row += 1

        # Width slider — controls window width of the Control Panel
        cp_width_val = int(self.config['style'].get('control_panel_width', {}).get('selected', 420))
        cp_width_lbl = QLabel(f"{cp_width_val}px")
        cp_width_lbl.setFixedWidth(50)
        cp_width_sl = self._raw_slider(200, 900, cp_width_val, 50, 10)
        cp_width_sl.setToolTip("Width of the Scoreboard Control Panel window in pixels.")
        def on_cp_width(v, lbl=cp_width_lbl):
            lbl.setText(f"{v}px")
            self.config['style']['control_panel_width']['selected'] = v
            if self.parent_window:
                self.parent_window.config['style']['control_panel_width']['selected'] = v
            mgr = self.parent_window.active_player_manager if self.parent_window else None
            if mgr:
                try:
                    mgr.resize(v, mgr.height())
                except RuntimeError:
                    pass
        cp_width_sl.valueChanged.connect(on_cp_width)
        self.combos['control_panel_width'] = cp_width_sl
        sec.grid.addWidget(QLabel("Width:"), sec.row, 0)
        sec.grid.addWidget(self._slider_widget(cp_width_sl, cp_width_lbl), sec.row, 1)
        sec.row += 1

        # Delta button width slider — controls the fixed pixel width of each delta button
        dbw_val = int(self.config['style'].get('delta_button_width', {}).get('selected', 32))
        dbw_lbl = QLabel(f"{dbw_val}px")
        dbw_lbl.setFixedWidth(45)
        dbw_sl = self._raw_slider(16, 80, dbw_val, 8, 2)
        dbw_sl.setToolTip("Fixed pixel width of each delta score button (16–80px).")
        def on_dbw(v, lbl=dbw_lbl):
            lbl.setText(f"{v}px")
            self.config['style']['delta_button_width']['selected'] = v
            if self.parent_window:
                self.parent_window.config['style']['delta_button_width']['selected'] = v
            mgr = self.parent_window.active_player_manager if self.parent_window else None
            if mgr:
                try:
                    mgr.refresh_delta_buttons()
                except RuntimeError:
                    pass
        dbw_sl.valueChanged.connect(on_dbw)
        self.combos['delta_button_width'] = dbw_sl
        sec.grid.addWidget(QLabel("Btn Width:"), sec.row, 0)
        sec.grid.addWidget(self._slider_widget(dbw_sl, dbw_lbl), sec.row, 1)
        sec.row += 1

        # Score column width slider
        scw_val = int(self.config['style'].get('score_column_width', {}).get('selected', 52))
        scw_lbl = QLabel(f"{scw_val}px")
        scw_lbl.setFixedWidth(45)
        scw_sl = self._raw_slider(30, 120, scw_val, 10, 2)
        scw_sl.setToolTip("Fixed pixel width of the score column (30\u2013120px).")
        def on_scw(v, lbl=scw_lbl):
            lbl.setText(f"{v}px")
            self.config['style']['score_column_width']['selected'] = v
            if self.parent_window:
                self.parent_window.config['style']['score_column_width']['selected'] = v
            mgr = self.parent_window.active_player_manager if self.parent_window else None
            if mgr:
                try:
                    mgr.refresh_delta_buttons()
                except RuntimeError:
                    pass
        scw_sl.valueChanged.connect(on_scw)
        self.combos['score_column_width'] = scw_sl
        sec.grid.addWidget(QLabel("Score Width:"), sec.row, 0)
        sec.grid.addWidget(self._slider_widget(scw_sl, scw_lbl), sec.row, 1)
        sec.row += 1

        # Name column minimum width slider
        ncw_val = int(self.config['style'].get('name_column_width', {}).get('selected', 80))
        ncw_lbl = QLabel(f"{ncw_val}px")
        ncw_lbl.setFixedWidth(45)
        ncw_sl = self._raw_slider(20, 300, ncw_val, 20, 5)
        ncw_sl.setToolTip("Minimum pixel width of the player name column (20\u2013300px).")
        def on_ncw(v, lbl=ncw_lbl):
            lbl.setText(f"{v}px")
            self.config['style']['name_column_width']['selected'] = v
            if self.parent_window:
                self.parent_window.config['style']['name_column_width']['selected'] = v
            mgr = self.parent_window.active_player_manager if self.parent_window else None
            if mgr:
                try:
                    mgr.refresh_delta_buttons()
                except RuntimeError:
                    pass
        ncw_sl.valueChanged.connect(on_ncw)
        self.combos['name_column_width'] = ncw_sl
        sec.grid.addWidget(QLabel("Name Width:"), sec.row, 0)
        sec.grid.addWidget(self._slider_widget(ncw_sl, ncw_lbl), sec.row, 1)
        sec.row += 1

        # Auto-send + Delay Together on one row, above the send delay slider
        auto_cb = QCheckBox("Auto-Send")
        auto_cb.setChecked(bool(self.config['style'].get('delta_auto_send', {}).get('selected', True)))
        auto_cb.setToolTip("Scores send automatically after the delay. Turn off to submit only manually.")
        self.combos['delta_auto_send'] = auto_cb

        dtog_cb = QCheckBox("Delay Together")
        dtog_cb.setChecked(bool(self.config['style'].get('delta_delay_together', {}).get('selected', False)))
        dtog_cb.setToolTip("All players share one timer for auto submitting — any score change resets the timer for everyone.")
        self.combos['delta_delay_together'] = dtog_cb

        toggles_layout = QHBoxLayout()
        toggles_layout.setSpacing(12)
        # Show toolbar toggle (the AUTO / BATCH / SUBMIT row in the control panel)
        stb_cb = QCheckBox("Show Toolbar Row")
        stb_cb.setChecked(bool(self.config['style'].get('cp_show_toolbar', {}).get('selected', True)))
        stb_cb.setToolTip("Show the 📌 / ⚡ / ⧉ / ⚙ / SUBMIT toolbar at the top of the Control Panel.")
        self.combos['cp_show_toolbar'] = stb_cb

        toggles_layout.addWidget(auto_cb)
        toggles_layout.addWidget(dtog_cb)
        toggles_layout.addWidget(stb_cb)
        toggles_layout.addStretch()
        sec.grid.addLayout(toggles_layout, sec.row, 0, 1, 2)
        sec.row += 1

        # Delta commit delay slider — how long after the last button press before sending
        dcd_val = int(self.config['style'].get('delta_commit_delay', {}).get('selected', 1500))
        dcd_lbl = QLabel("Instant" if dcd_val == 0 else f"{dcd_val / 1000:.2g}s")
        dcd_lbl.setFixedWidth(45)
        dcd_sl = self._raw_slider(0, 5000, dcd_val, 250, 50)
        dcd_sl.setToolTip("How long after the last delta button press before the score is sent (0 = instant, up to 5s).")
        def on_dcd(v, lbl=dcd_lbl):
            lbl.setText("Instant" if v == 0 else f"{v / 1000:.2g}s")
            self.config['style']['delta_commit_delay']['selected'] = v
            if self.parent_window:
                self.parent_window.config['style']['delta_commit_delay']['selected'] = v
        dcd_sl.valueChanged.connect(on_dcd)
        self.combos['delta_commit_delay'] = dcd_sl
        sec.grid.addWidget(QLabel("Send Delay:"), sec.row, 0)
        sec.grid.addWidget(self._slider_widget(dcd_sl, dcd_lbl), sec.row, 1)
        sec.row += 1

    def _build_popups_section(self, sec, tt):
        cfg = self.config['style']

        # Popup mode
        pe_combo = QComboBox()
        pe_combo.setFocusPolicy(Qt.FocusPolicy.StrongFocus)
        for opt in ("enabled", "text only", "disabled"):
            pe_combo.addItem(opt)
        pe_combo.setCurrentText(str(cfg.get('score_popup_enabled', {}).get('selected', 'enabled')))
        pe_combo.setToolTip(tt.get('score_popup_enabled', ''))
        test_btn = QPushButton("TEST POPUP")
        test_btn.setFixedWidth(100)
        test_btn.clicked.connect(self.show_test_popup)
        sec.grid.addWidget(QLabel("Popup Mode:"), sec.row, 0)
        sec.grid.addLayout(self._hbox(pe_combo, test_btn), sec.row, 1)
        sec.row += 1
        self.combos['score_popup_enabled'] = pe_combo

        # Popup size
        ps_val = int(cfg.get('score_popup_size', {}).get('selected', 100))
        ps_lbl = QLabel(f"{ps_val}%")
        ps_lbl.setFixedWidth(40)
        ps_sl = self._raw_slider(25, 300, ps_val, 10, 5)
        ps_sl.setToolTip(tt.get('score_popup_size', ''))
        def on_popup_size(v, lbl=ps_lbl):
            lbl.setText(f"{v}%")
            if self.parent_window:
                self.parent_window.config['style']['score_popup_size']['selected'] = v
        ps_sl.valueChanged.connect(on_popup_size)
        sec.grid.addWidget(QLabel("Popup Size:"), sec.row, 0)
        sec.grid.addWidget(self._slider_widget(ps_sl, ps_lbl), sec.row, 1)
        sec.row += 1
        self.combos['score_popup_size'] = ps_sl

        # Popup move distance (legacy px->% conversion)
        raw_val = cfg.get('score_popup_move', {}).get('selected', 10)
        try:
            raw_num = float(raw_val)
        except Exception:
            raw_num = 10.0
        screen_h = QApplication.primaryScreen().geometry().height()
        pm_val = int((raw_num / max(1, screen_h)) * 100) if raw_num > 100 else int(raw_num)
        pm_lbl = QLabel(f"{pm_val}%")
        pm_lbl.setFixedWidth(40)
        pm_sl = self._raw_slider(0, 100, pm_val, 5, 1)
        pm_sl.setToolTip(tt.get('score_popup_move', ''))
        def on_popup_move(v, lbl=pm_lbl):
            lbl.setText(f"{v}%")
            if self.parent_window:
                self.parent_window.config['style']['score_popup_move']['selected'] = int(v)
        pm_sl.valueChanged.connect(on_popup_move)
        sec.grid.addWidget(QLabel("Move Distance:"), sec.row, 0)
        sec.grid.addWidget(self._slider_widget(pm_sl, pm_lbl), sec.row, 1)
        sec.row += 1
        self.combos['score_popup_move'] = pm_sl

        # Popup time
        pt_lay, pt_inp = self._time_input(cfg.get('score_popup_time', {}).get('selected', 500))
        pt_inp.setToolTip(tt.get('score_popup_time', ''))
        sec.grid.addWidget(QLabel("Popup Time:"), sec.row, 0)
        sec.grid.addLayout(pt_lay, sec.row, 1)
        sec.row += 1
        self.combos['score_popup_time'] = pt_inp

        # PT text
        pt_text_inp = QLineEdit()
        pt_text_inp.setFixedHeight(28)
        pt_text_inp.setAlignment(Qt.AlignmentFlag.AlignCenter)
        pt_text_inp.setText(str(cfg.get('score_popup_pt_text', {}).get('selected', 'PT')))
        pt_text_inp.setToolTip(tt.get('score_popup_pt_text', ''))
        sec.grid.addWidget(QLabel("PT Text:"), sec.row, 0)
        sec.grid.addWidget(pt_text_inp, sec.row, 1)
        sec.row += 1
        self.combos['score_popup_pt_text'] = pt_text_inp

        # Popup area / margins
        margins_inp = QLineEdit()
        margins_inp.setFixedWidth(150)
        margins_inp.setFixedHeight(28)
        margins_inp.setAlignment(Qt.AlignmentFlag.AlignCenter)
        margins_inp.setToolTip(tt.get('score_popup_margins', ''))
        mv = cfg.get('score_popup_margins', {}).get('selected', [[15, 85], [15, 85]])
        if isinstance(mv, list) and len(mv) == 2:
            margins_inp.setText(f"[[{mv[0][0]},{mv[0][1]}],[{mv[1][0]},{mv[1][1]}]]")
        else:
            margins_inp.setText("[[15,85],[15,85]]")
        set_btn = QPushButton("🎯 SET AREA")
        set_btn.setFixedWidth(100)
        set_btn.clicked.connect(lambda: self.set_popup_area(margins_inp))
        sec.grid.addWidget(QLabel("Popup Area:"), sec.row, 0)
        sec.grid.addLayout(self._hbox(margins_inp, set_btn), sec.row, 1)
        sec.row += 1
        self.combos['score_popup_margins'] = margins_inp

    # ─── init_ui ────────────────────────────────────────────────────────────

    def init_ui(self):
        """Initialize dialog UI with collapsible sections."""
        tooltips = {
            "default_scale":           "Set the overall size of the scoreboard window.",
            "default_transparency":    "Adjust the transparency of the scoreboard background.",
            "row_spacing":             "Adjust the vertical spacing between score rows (0-20 pixels).",
            "column_spacing":          "Adjust the horizontal spacing between score columns (0-50 pixels).",
            "default_alignment":       "Choose the default screen alignment for the scoreboard.<br>'current' uses current position.",
            "snap_to_grid":            "Snap the scoreboard window to a grid when moving.",
            "center_headers":          "Center the column headers in the score table.",
            "header_bold":             "Display column headers in bold text.",
            "header_underline":        "Underline the column headers.",
            "decimal_display":         "Show scores as decimals instead of fractions.",
            "hide_zero_scores":        "Hide players with a score of 0 from the scoreboard.",
            "outline_thickness":       "Thickness of text outlines (0 = disabled, 1-10 pixels).",
            "align_gap":               "Leave a gap from the screen edge when aligning left/right.",
            "keep_on_screen":          "Automatically adjust position to keep the scoreboard on screen.",
            "team_headers_enabled":    "Show a heading for each team. Turn off to use one column header with dividers between groups.",
            "no_team_enabled":         "Group unassigned players under NO TEAM when teams are in use. Turn off to list them below the teams.",
            "team_totals_enabled":     "Show total points in each team heading.",
            "background_color":        "Set the background color of the scoreboard.",
            "text_color":              "Set the text color for the scoreboard.",
            "highlight_intensity":     "Adjust the intensity of the score change player highlight color.",
            "highlight_time":          "How long the score change player highlight stays visible (milliseconds).",
            "highlight_player_colors": "Use unique colors for each player's highlight.",
            "show_score_changes":      "Display score changes [+1] next to player names.",
            "rules_font":              "Font used for the rules section.",
            "score_font":              "Font used for the player names, scores, and score popup(if enabled).",
            "text_bold":               "Display all scores in bold text.",
            "auto_format_rules":       "Automatically format the rules section for readability.",
            "score_popup_enabled":     "Show popups for score changes (enabled, text only, or disabled).<br>Clicking a popup destroys it.",
            "score_popup_size":        "Adjust the size of score popups (25% to 300%).",
            "score_popup_move":        "Adjust movement distance as a percentage of screen height (0-100%).",
            "score_popup_time":        "How long the popup stays visible (milliseconds).",
            "score_popup_pt_text":     "Text to display for points (e.g., 'PT', 'POINT').<br>An 's' will be added automatically for multiple points<br>if the text doesn't already end with 's'.",
            "footer_notes_enabled":    "Show or hide the footer notes section.",
            "score_popup_margins":     "Define the screen area for score popups as [[X_min, X_max], [Y_min, Y_max]] in percentages.<br>Example: [[15,85],[15,85]] means popups appear in the center 70% of screen.<br>Click 'SET AREA' to draw the area visually.",
            "delta_buttons":           "Comma-separated score adjustment values for the player manager buttons (e.g. -1,+1,+2,+3).",
            "control_panel_on_top":    "Keep the Scoreboard Control Panel above other windows.",
            "player_sort":             "Order players in the Control Panel:<br>Added (sheet order), Points (high to low), or A–Z.",
            "archive_host_name":       "Default host name used by the ARCHIVE button in the Scoreboard Control Panel.",
        }
        self.setWindowTitle(f"Scoreboard Settings v{VERSION}")
        self.setModal(False)

        # Simple namespace to let section builders write into a grid
        class _Sec:
            pass

        # ── Spreadsheet (always visible, above the tabs) ───────────────────
        top_grid = QGridLayout()
        sheet_combo = QComboBox()
        sheet_combo.setFocusPolicy(Qt.FocusPolicy.StrongFocus)
        for opt in self.config.get("spreadsheet", {}).get("options", []):
            sheet_combo.addItem(opt["title"])
        current_sheet = self.config.get("spreadsheet", {}).get("selected", {}).get("title", "")
        idx = sheet_combo.findText(current_sheet)
        if idx >= 0:
            sheet_combo.setCurrentIndex(idx)
        add_sheet_btn = QPushButton("+"); add_sheet_btn.setFixedWidth(30)
        add_sheet_btn.clicked.connect(lambda: self.add_spreadsheet_option(sheet_combo))
        rm_sheet_btn = QPushButton("x"); rm_sheet_btn.setFixedWidth(30)
        rm_sheet_btn.clicked.connect(lambda: self.remove_spreadsheet_option(sheet_combo))
        edit_sheet_btn = QPushButton("✏"); edit_sheet_btn.setFixedWidth(30)
        edit_sheet_btn.setToolTip("Edit offline sheet settings")
        edit_sheet_btn.clicked.connect(lambda: self.edit_offline_sheet_option(sheet_combo))

        def _update_edit_btn():
            cur = sheet_combo.currentText()
            is_offline = any(
                o["title"] == cur and o.get("offline")
                for o in self.config.get("spreadsheet", {}).get("options", [])
            )
            edit_sheet_btn.setEnabled(is_offline)

        sheet_combo.currentTextChanged.connect(lambda _: _update_edit_btn())
        _update_edit_btn()
        self.combos["spreadsheet"] = sheet_combo
        top_grid.addWidget(QLabel("Spreadsheet:"), 0, 0)
        top_grid.addLayout(self._hbox(sheet_combo, add_sheet_btn, rm_sheet_btn, edit_sheet_btn), 0, 1)

        # ── Tabs — one page per group of settings ──────────────────────────
        def _make_tab(builders):
            tab = QWidget()
            v = QVBoxLayout(tab)
            v.setContentsMargins(10, 10, 10, 10)
            g = QGridLayout()
            g.setColumnMinimumWidth(0, 110)
            sec = _Sec(); sec.grid = g; sec.row = 0
            for build in builders:
                build(sec, tooltips)
            self._sync_label_tooltips(g)
            v.addLayout(g)
            v.addStretch(1)  # keep rows top-aligned; don't stretch to fill
            return tab

        tabs = QTabWidget()
        tabs.addTab(_make_tab([self._build_window_section,
                               self._build_colors_section]), "Window")
        tabs.addTab(_make_tab([self._build_rules_section,
                               self._build_scores_section,
                               self._build_outline_section,
                               self._build_highlights_section]), "Rules && Scores")
        tabs.addTab(_make_tab([self._build_popups_section]), "Popups")
        tabs.addTab(_make_tab([self._build_control_panel_section]), "Control Panel")

        layout = QVBoxLayout()
        layout.addLayout(top_grid)
        layout.addWidget(tabs)

        # Action buttons
        btn_row = QHBoxLayout()
        apply_btn = QPushButton("APPLY AND SAVE")
        apply_btn.setMinimumWidth(100)
        apply_btn.setToolTip("Apply the current settings.")
        apply_btn.clicked.connect(self.apply_settings)
        save_def_btn = QPushButton("SAVE AS DEFAULTS")
        save_def_btn.setMaximumWidth(140)
        save_def_btn.setToolTip("Save the current settings as your new default values.")
        save_def_btn.clicked.connect(self.save_to_defaults)
        reset_btn = QPushButton("RESET TO DEFAULTS")
        reset_btn.setMaximumWidth(140)
        reset_btn.setToolTip("Reset all settings to default values<br>(Right-click to reset to system defaults).")
        reset_btn.clicked.connect(self.reset_to_defaults)
        reset_btn.setContextMenuPolicy(Qt.ContextMenuPolicy.CustomContextMenu)
        reset_btn.customContextMenuRequested.connect(self.reset_to_system_defaults)
        btn_row.addWidget(apply_btn)
        btn_row.addWidget(save_def_btn)
        btn_row.addWidget(reset_btn)
        layout.addLayout(btn_row)
        self.setLayout(layout)
        self.adjustSize()

    # ─── reset / apply ──────────────────────────────────────────────────────

    def _apply_defaults_to_ui(self, defaults):
        """Push values from a defaults dict into all UI widgets."""
        sheet_combo = self.combos.get("spreadsheet")
        if sheet_combo:
            sheet_options = [opt["title"] for opt in defaults.get("spreadsheet", {}).get("options", [])]
            sheet_combo.clear()
            for opt in sheet_options:
                sheet_combo.addItem(opt)
            current_sheet = defaults.get("spreadsheet", {}).get("selected", {}).get("title", "")
            idx = sheet_combo.findText(current_sheet)
            if idx >= 0:
                sheet_combo.setCurrentIndex(idx)

        if hasattr(self, 'font_sync_btn'):
            rf = defaults['style'].get('rules_font', {}).get('selected', 'Arial')
            sf = defaults['style'].get('score_font', {}).get('selected', 'Consolas')
            match = (rf == sf)
            self.font_sync_enabled = match
            self.font_sync_btn.setChecked(match)
            self.font_sync_btn.setText("🔗" if match else "🔓")

        style_defaults = defaults.get("style", {})
        for key, combo in self.combos.items():
            if key == "spreadsheet":
                continue
            if key not in style_defaults:
                continue
            default_val = style_defaults[key]["selected"]
            self.config['style'][key]['selected'] = default_val
            if key == "score_popup_margins":
                val = default_val
                if isinstance(val, list) and len(val) == 2:
                    combo.setText(f"[[{val[0][0]},{val[0][1]}],[{val[1][0]},{val[1][1]}]]")
                else:
                    combo.setText("[[15,85],[15,85]]")
            elif key == "score_popup_pt_text":
                combo.setText(str(default_val))
            elif key == "delta_buttons":
                combo.setText(str(default_val))
            elif key == "archive_host_name" and hasattr(combo, 'setText'):
                combo.setText(str(default_val))
            elif key == "score_popup_time" and hasattr(combo, 'setText'):
                try:
                    combo.setText(f"{float(default_val) / 1000:.1f}")
                except Exception:
                    combo.setText("0.5")
            elif key == "highlight_time" and hasattr(combo, 'setText'):
                try:
                    combo.setText(f"{float(default_val) / 1000:.1f}")
                except Exception:
                    combo.setText("20.0")
            elif key == "player_sort" and hasattr(combo, 'findData'):
                idx = combo.findData(default_val)
                combo.setCurrentIndex(idx if idx >= 0 else 0)
            elif hasattr(combo, 'setChecked'):
                combo.setChecked(bool(default_val))
            elif hasattr(combo, 'setValue') and not hasattr(combo, 'currentText'):
                if key == "default_transparency":
                    combo.setValue(int(float(default_val) * 100))
                else:
                    combo.setValue(int(default_val))
            elif hasattr(combo, 'findText') and hasattr(combo, 'setCurrentIndex'):
                if key == "text_color" and "background_color" in self.combos:
                    bg_combo = self.combos["background_color"]
                    combo.clear()
                    for i in range(bg_combo.count()):
                        combo.addItem(bg_combo.itemText(i))
                idx = combo.findText(str(default_val))
                if idx >= 0:
                    combo.setCurrentIndex(idx)

    def reset_to_defaults(self):
        """Set all controls to default values (does not apply until APPLY is pressed)."""
        reply = QMessageBox.question(
            self,
            "Reset to Defaults",
            "Are you sure you want to reset all settings to their default values?\n\nYou will need to press Apply to save these changes.",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
            QMessageBox.StandardButton.No
        )
        if reply != QMessageBox.StandardButton.Yes:
            return
        defaults = deepcopy(default_config)
        if self.config.get('default_settings'):
            saved = self.config['default_settings']
            if 'style' in saved:
                for k, v in saved['style'].items():
                    if k in defaults['style']:
                        defaults['style'][k] = deepcopy(v)
            if 'spreadsheet' in saved:
                defaults['spreadsheet'] = deepcopy(saved['spreadsheet'])
        self._apply_defaults_to_ui(defaults)

    def save_to_defaults(self):
        """Save current settings as the new defaults."""
        reply = QMessageBox.question(
            self,
            "Save to Defaults",
            "Are you sure you want to save the current settings as your new defaults?\n\nThis will replace the default values used when resetting.",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
            QMessageBox.StandardButton.No
        )
        if reply != QMessageBox.StandardButton.Yes:
            return
        self.config['default_settings'] = deepcopy(self.config)
        if 'default_settings' in self.config['default_settings']:
            del self.config['default_settings']['default_settings']
        if self.parent_window:
            self.parent_window.save_config()

    def reset_to_system_defaults(self):
        """Reset to built-in system defaults (right-click on Reset button)."""
        reply = QMessageBox.question(
            self,
            "Reset to System Defaults",
            "Are you sure you want to reset all settings to the original built-in defaults?\n\nThis ignores any saved custom defaults.\n\nYou will need to press Apply to save these changes.",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
            QMessageBox.StandardButton.No
        )
        if reply != QMessageBox.StandardButton.Yes:
            return
        self._apply_defaults_to_ui(deepcopy(default_config))

    def closeEvent(self, event):
        """Save dialog position when closing."""
        if self.parent_window:
            pos = self.pos()
            self.parent_window.config['settings_dialog_position'] = {"x": pos.x(), "y": pos.y()}
            self.parent_window.save_config()
        event.accept()

    def show_test_popup(self):
        """Show a test score popup using the current popup mode."""
        if self.parent_window:
            popup_mode = self.combos["score_popup_enabled"].currentText()
            text_only = (popup_mode == "text only")
            rand_num = random.randint(1, 999)
            player_name = f"TestPlayer{rand_num}"
            possible_scores = [1, 2, 5, 10, -1, -2, 0.5, 3.5]
            score_val = random.choice(possible_scores)
            decimal_display = self.parent_window.config['style'].get('decimal_display', {}).get('selected', False)
            score = format_fraction(score_val, decimal_display)
            popup = ScorePopup(player_name, score, self.parent_window, text_only=text_only)
            popup.show()

    def set_popup_area(self, margin_widget):
        """Open area selector to visually set the popup area."""
        try:
            # Show the selector on whatever screen the scoreboard currently lives on,
            # so the drawn area maps to the same screen the popups will appear on.
            screen_geom = self.parent_window.current_screen_geometry() if self.parent_window else QApplication.primaryScreen().geometry()
            self.area_selector = AreaSelectorWidget(self, margin_widget, screen_geom)
            self.area_selector.setGeometry(screen_geom)
            self.area_selector.show()
            self.area_selector.showFullScreen()
        except Exception as e:
            print(f"Error opening area selector: {e}")
            traceback.print_exc()

    def apply_settings(self):
        """Apply settings without closing."""
        spreadsheet_changed = False

        for key, combo in self.combos.items():
            if key == "score_popup_margins":
                try:
                    text = combo.text().strip()
                    match = re.match(r'\[\[([0-9]+),([0-9]+)\],\[([0-9]+),([0-9]+)\]\]', text)
                    if match:
                        x1, x2, y1, y2 = map(int, match.groups())
                        self.config['style'][key]['selected'] = [[x1, x2], [y1, y2]]
                except Exception:
                    pass
                continue
            if key == "score_popup_pt_text":
                self.config['style'][key]['selected'] = combo.text().strip() if hasattr(combo, 'text') else 'PT'
                continue
            if key == "delta_buttons":
                self.config['style'][key]['selected'] = combo.text().strip() if hasattr(combo, 'text') else '-1,+1,+2,+3'
                if self.parent_window and self.parent_window.active_player_manager:
                    try:
                        self.parent_window.active_player_manager.refresh_delta_buttons()
                    except Exception:
                        pass
                continue
            if key == "archive_host_name":
                self.config['style'][key]['selected'] = combo.text().strip() if hasattr(combo, 'text') else ''
                if self.parent_window:
                    self.parent_window.config['style'][key]['selected'] = self.config['style'][key]['selected']
                continue
            if key == "control_panel_open":
                # Handled in real-time by on_cp_toggle; sync config and save explicitly here
                val = bool(combo.isChecked()) if hasattr(combo, 'isChecked') else False
                self.config['style'][key]['selected'] = val
                if self.parent_window:
                    self.parent_window.config['style'][key]['selected'] = val
                    self.parent_window.save_config()
                continue
            if key == "control_panel_on_top":
                val = bool(combo.isChecked()) if hasattr(combo, 'isChecked') else False
                self.config['style'][key]['selected'] = val
                if self.parent_window:
                    self.parent_window.config['style'][key]['selected'] = val
                mgr = self.parent_window.active_player_manager if self.parent_window else None
                if mgr:
                    try:
                        mgr._set_keep_on_top(val)
                    except Exception:
                        pass
                continue
            if key == "control_panel_width":
                v = combo.value() if hasattr(combo, 'value') else 420
                self.config['style'][key]['selected'] = v
                if self.parent_window:
                    self.parent_window.config['style'][key]['selected'] = v
                mgr = self.parent_window.active_player_manager if self.parent_window else None
                if mgr:
                    try:
                        mgr.resize(v, mgr.height())
                    except Exception:
                        pass
                continue
            if key == "delta_delay_together":
                val = bool(combo.isChecked()) if hasattr(combo, 'isChecked') else False
                self.config['style'][key]['selected'] = val
                if self.parent_window:
                    self.parent_window.config['style'][key]['selected'] = val
                mgr = self.parent_window.active_player_manager if self.parent_window else None
                if mgr:
                    try:
                        mgr._delay_together = val
                        if hasattr(mgr, '_together_btn'):
                            mgr._together_btn.blockSignals(True)
                            mgr._together_btn.setChecked(val)
                            mgr._together_btn.blockSignals(False)
                    except Exception:
                        pass
                continue
            if key == "delta_auto_send":
                val = bool(combo.isChecked()) if hasattr(combo, 'isChecked') else True
                self.config['style'][key]['selected'] = val
                if self.parent_window:
                    self.parent_window.config['style'][key]['selected'] = val
                mgr = self.parent_window.active_player_manager if self.parent_window else None
                if mgr:
                    try:
                        mgr._auto_send = val
                        if hasattr(mgr, '_auto_btn'):
                            mgr._auto_btn.blockSignals(True)
                            mgr._auto_btn.setChecked(val)
                            mgr._auto_btn.blockSignals(False)
                    except Exception:
                        pass
                continue
            if key == "player_sort":
                val = combo.currentData() if hasattr(combo, 'currentData') else 'added'
                if val not in ('added', 'points', 'az'):
                    val = 'added'
                self.config['style'][key]['selected'] = val
                if self.parent_window:
                    self.parent_window.config['style'].setdefault('player_sort', {'selected': 'added'})['selected'] = val
                    mgr = self.parent_window.active_player_manager
                    if mgr:
                        try:
                            mgr._update_sort_button()
                            mgr._refresh_players()
                        except (RuntimeError, AttributeError):
                            pass
                continue
            if key == "cp_show_toolbar":
                val = bool(combo.isChecked()) if hasattr(combo, 'isChecked') else True
                self.config['style'][key]['selected'] = val
                if self.parent_window:
                    self.parent_window.config['style'][key]['selected'] = val
                mgr = self.parent_window.active_player_manager if self.parent_window else None
                if mgr:
                    try:
                        if hasattr(mgr, '_toolbar_widget'):
                            mgr._toolbar_widget.setVisible(val)
                    except Exception:
                        pass
                continue
            if hasattr(combo, 'isChecked'):
                self.config['style'][key]['selected'] = combo.isChecked()
                continue
            if hasattr(combo, 'value') and not hasattr(combo, 'currentText'):
                if key == "default_transparency":
                    self.config['style'][key]['selected'] = round(combo.value() / 100, 2)
                else:
                    self.config['style'][key]['selected'] = combo.value()
                continue
            value = (combo.currentText() if hasattr(combo, 'currentText')
                     else combo.text() if hasattr(combo, 'text') else None)
            if key == "default_alignment":
                if value == "current" and self.parent_window:
                    pos = self.parent_window.pos()
                    self.config['style'][key]['position'] = {"x": pos.x(), "y": pos.y()}
                self.config['style'][key]['selected'] = value
                continue
            if key == "spreadsheet":
                old_sheet = self.config.get("spreadsheet", {}).get("selected", {}).get("id", "")
                for opt in self.config.get("spreadsheet", {}).get("options", []):
                    if opt["title"] == value:
                        if opt["id"] != old_sheet:
                            spreadsheet_changed = True
                        self.config["spreadsheet"]["selected"] = opt
                        break
                continue
            if key == "score_popup_time":
                try:
                    secs = float(value)
                except Exception:
                    secs = 0.5
                self.config['style'][key]['selected'] = int(max(0.1, secs) * 1000)
                continue
            if key == "highlight_time":
                try:
                    secs = float(value)
                except Exception:
                    secs = 20.0
                self.config['style'][key]['selected'] = int(max(0.1, secs) * 1000)
                continue
            if key != "score_popup_enabled":
                if isinstance(value, str) and value.lower() in ("true", "false"):
                    value = value.lower() == "true"
                elif isinstance(value, str) and value.replace(".", "", 1).isdigit():
                    value = float(value) if "." in value else int(value)
            self.config['style'][key]['selected'] = value

        if self.parent_window:
            self.parent_window.config = self.config
            self.parent_window.save_config()
            self.parent_window.snap_to_grid_enabled = self.config['style'].get('snap_to_grid', {}).get('selected', True)
            scale_index = self.config['style'].get('default_scale', {}).get('selected', 3)
            if isinstance(scale_index, int):
                self.parent_window.current_scale_index = scale_index
                self.parent_window.scaling_factor = self.parent_window.scaling_levels[scale_index]
            self.parent_window.update_background_style()
            if spreadsheet_changed:
                self.parent_window.connect_sheet()
            alignment = self.config['style']['default_alignment']['selected']
            if alignment == "left":
                self.parent_window.align_left()
            elif alignment == "right":
                self.parent_window.align_right()
            elif alignment == "current":
                pos = self.config['style']['default_alignment'].get('position', {'x': 0, 'y': 0})
                self.parent_window.move(pos['x'], pos['y'])
            self.parent_window.redraw_window()

    def add_color_option(self, key, combo):
        """Add a new color option via dialog."""
        color, ok = QInputDialog.getText(self, "Add Color", "Enter color name or hex code (e.g., #FF0000):")
        if ok and color.strip():
            color = color.strip()
            if not QColor(color).isValid():
                QMessageBox.warning(self, "Invalid Color", f"'{color}' is not a valid color name or hex code.")
                return
            if 'options' not in self.config['style'][key]:
                self.config['style'][key]['options'] = []
            if color not in self.config['style'][key]['options']:
                self.config['style'][key]['options'].append(color)
                combo.addItem(color)
                combo.setCurrentText(color)
                if key == "background_color" and "text_color" in self.combos:
                    tc = self.combos["text_color"]
                    tc.clear()
                    for i in range(combo.count()):
                        tc.addItem(combo.itemText(i))

    def remove_color_option(self, key, combo):
        """Remove the currently selected color option."""
        current_text = combo.currentText()
        if current_text and 'options' in self.config['style'][key]:
            options = self.config['style'][key]['options']
            if len(options) > 1 and current_text in options:
                options.remove(current_text)
                combo.removeItem(combo.currentIndex())
                if key == "background_color" and "text_color" in self.combos:
                    tc = self.combos["text_color"]
                    tc.clear()
                    for i in range(combo.count()):
                        tc.addItem(combo.itemText(i))

    def add_spreadsheet_option(self, combo):
        """Prompt for sheet type, then show the appropriate creation dialog."""
        choice_dlg = QDialog(self)
        choice_dlg.setWindowTitle("Add Sheet")
        choice_dlg.setModal(True)
        lyt = QVBoxLayout()
        lyt.addWidget(QLabel("What type of sheet would you like to add?"))
        online_btn  = QPushButton("Online (Google Sheet)")
        offline_btn = QPushButton("Offline (Local)")
        cancel_btn  = QPushButton("Cancel")
        lyt.addWidget(online_btn)
        lyt.addWidget(offline_btn)
        lyt.addWidget(cancel_btn)
        choice_dlg.setLayout(lyt)
        online_btn.clicked.connect(lambda: (choice_dlg.done(1)))
        offline_btn.clicked.connect(lambda: (choice_dlg.done(2)))
        cancel_btn.clicked.connect(choice_dlg.reject)
        result = choice_dlg.exec()
        if result == 1:
            self._add_online_sheet_option(combo)
        elif result == 2:
            new_opt = self._add_offline_sheet_option(combo)
            if new_opt:
                self.config['spreadsheet']['options'].append(new_opt)
                combo.addItem(new_opt["title"])
                combo.setCurrentText(new_opt["title"])

    def _add_online_sheet_option(self, combo):
        """Original Google Sheet add dialog."""
        dialog = QDialog(self)
        dialog.setWindowTitle("Add Online Spreadsheet")
        dialog.setModal(True)
        layout = QVBoxLayout()
        warning = QLabel(
            "⚠️ Instructions:\n\n"
            "1. Enter a display name for the spreadsheet\n"
            "2. Enter the spreadsheet ID from the URL\n"
            "   (the long string between /d/ and /edit)\n\n"
            "Example URL:\n"
            "https://docs.google.com/spreadsheets/d/YOUR_ID_HERE/edit\n\n"
            "The service account must have read access to this spreadsheet.\n"
            "Setting the sheet to be viewable to anyone with a link is enough."
        )
        warning.setWordWrap(True)
        warning.setStyleSheet("color: #666; padding: 10px; background-color: #f0f0f0; border-radius: 5px;")
        layout.addWidget(warning)
        form_layout = QFormLayout()
        title_input = QLineEdit()
        title_input.setPlaceholderText("e.g., My Scoreboard")
        id_input = QLineEdit()
        id_input.setPlaceholderText("e.g., 1Bf-WhX_a4mXT53CGpNJ8...")
        form_layout.addRow("Title:", title_input)
        form_layout.addRow("Spreadsheet ID:", id_input)
        layout.addLayout(form_layout)
        button_layout = QHBoxLayout()
        add_btn = QPushButton("Add")
        cancel_btn = QPushButton("Cancel")

        def on_add():
            title = title_input.text().strip()
            sheet_id = id_input.text().strip()
            if not title or not sheet_id:
                QMessageBox.warning(dialog, "Missing Information", "Both title and ID are required.")
                return
            for opt in self.config['spreadsheet']['options']:
                if opt['title'] == title or opt['id'] == sheet_id:
                    QMessageBox.warning(dialog, "Duplicate Entry",
                        "A spreadsheet with this title or ID already exists.")
                    return
            new_sheet = {"title": title, "id": sheet_id}
            self.config['spreadsheet']['options'].append(new_sheet)
            combo.addItem(title)
            combo.setCurrentText(title)
            dialog.accept()

        add_btn.clicked.connect(on_add)
        cancel_btn.clicked.connect(dialog.reject)
        button_layout.addWidget(add_btn)
        button_layout.addWidget(cancel_btn)
        layout.addLayout(button_layout)
        dialog.setLayout(layout)
        dialog.resize(450, 300)
        dialog.exec()

    def _add_offline_sheet_option(self, combo, prefill=None):
        """Dialog to create (or edit via prefill) an offline local sheet."""
        is_edit = prefill is not None
        dialog = QDialog(self)
        dialog.setWindowTitle("Edit Offline Sheet" if is_edit else "Add Offline Sheet")
        dialog.setModal(True)
        layout = QVBoxLayout()
        form = QFormLayout()

        title_input = QLineEdit()
        title_input.setPlaceholderText("e.g., Game Night Board")
        if is_edit:
            title_input.setText(prefill.get("title", ""))

        rules_input = QTextEdit()
        rules_input.setPlaceholderText("Optional rules text shown on the scoreboard")
        rules_input.setFixedHeight(100)
        if is_edit:
            rules_input.setPlainText(prefill.get("rules", ""))

        points_input = QLineEdit()
        points_input.setPlaceholderText("PTs")
        if is_edit:
            points_input.setText(prefill.get("points_header", "PTs"))

        player_input = QLineEdit()
        player_input.setPlaceholderText("PLAYER")
        if is_edit:
            player_input.setText(prefill.get("player_header", "PLAYER"))

        form.addRow("Title:", title_input)
        form.addRow("Rules:", rules_input)
        form.addRow("Points header:", points_input)
        form.addRow("Player header:", player_input)
        layout.addLayout(form)

        btn_row = QHBoxLayout()
        ok_btn     = QPushButton("Save" if is_edit else "Add")
        cancel_btn = QPushButton("Cancel")

        def on_ok():
            title          = title_input.text().strip()
            rules          = rules_input.toPlainText()
            points_header  = points_input.text().strip() or "PTs"
            player_header  = player_input.text().strip() or "PLAYER"
            if not title:
                QMessageBox.warning(dialog, "Missing Title", "A title is required.")
                return
            if not is_edit:
                for opt in self.config['spreadsheet']['options']:
                    if opt['title'] == title:
                        QMessageBox.warning(dialog, "Duplicate", "A sheet with this title already exists.")
                        return
            safe = re.sub(r'[^\w\-]', '_', title).strip('_').lower() or 'offline'
            new_opt = {
                "title":          title,
                "id":             f"__offline__{safe}",
                "offline":        True,
                "json_path":      os.path.join(OFFLINE_SHEETS_DIR, f"scoreboard_{safe}.json"),
                "rules":          rules,
                "points_header":  points_header,
                "player_header":  player_header,
            }
            dialog.accept()
            dialog._result_opt = new_opt

        ok_btn.clicked.connect(on_ok)
        cancel_btn.clicked.connect(dialog.reject)
        btn_row.addWidget(ok_btn)
        btn_row.addWidget(cancel_btn)
        layout.addLayout(btn_row)
        dialog.setLayout(layout)
        dialog.resize(420, 320)
        dialog._result_opt = None
        dialog.exec()
        return dialog._result_opt

    def edit_offline_sheet_option(self, combo):
        """Edit the rules/headers of the currently selected offline sheet."""
        current_text = combo.currentText()
        options      = self.config['spreadsheet']['options']
        target       = next((o for o in options if o['title'] == current_text and o.get('offline')), None)
        if not target:
            return
        result = self._add_offline_sheet_option(combo, prefill=target)
        if result is None:
            return
        # Keep the original json_path — don't rename the data file on title change
        result["json_path"] = target.get("json_path", result["json_path"])
        # Update the option in place
        target.update(result)
        # If this is the currently selected sheet, refresh selected too and reconnect
        sel = self.config['spreadsheet'].get('selected', {})
        if sel.get('title') == current_text:
            sel.update(result)
            self.parent_window.connect_sheet()
        # Rename the item in the combo if title changed
        idx = combo.currentIndex()
        combo.setItemText(idx, result["title"])
        combo.setCurrentText(result["title"])
        self.parent_window.save_config()

    def remove_spreadsheet_option(self, combo):
        """Remove the currently selected spreadsheet option."""
        current_text = combo.currentText()
        if not current_text:
            return
        options = self.config['spreadsheet']['options']
        if len(options) <= 1:
            QMessageBox.warning(self, "Cannot Remove", "At least one spreadsheet must remain.")
            return
        target_opt = next((o for o in options if o['title'] == current_text), None)
        if target_opt is None:
            return
        is_offline = target_opt.get("offline", False)
        extra_msg = "\n\nThe local data file for this scoreboard will also be deleted." if is_offline else ""
        reply = QMessageBox.question(
            self,
            "Remove Scoreboard",
            f"Are you sure you want to remove \u2018{current_text}\u2019?{extra_msg}",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
            QMessageBox.StandardButton.No,
        )
        if reply != QMessageBox.StandardButton.Yes:
            return
        if is_offline:
            json_path = target_opt.get("json_path", "")
            if json_path:
                for path in (json_path, json_path.replace(".json", "_history.json")):
                    try:
                        if os.path.exists(path):
                            os.remove(path)
                    except OSError as e:
                        print(f"Warning: could not delete {path}: {e}")
        for i, opt in enumerate(options):
            if opt['title'] == current_text:
                options.pop(i)
                combo.removeItem(combo.currentIndex())
                break


# ========== PLAYER MANAGER DIALOG ==========
_LEADERBOARD_NAMES_FILE = os.path.join(SCOREBOARD_DATA_DIR, "scoreboard_leaderboard.json")

def _read_offline_player_names(path):
    try:
        with open(path, encoding="utf-8") as f:
            names = json.load(f)
    except FileNotFoundError:
        return []
    if not isinstance(names, list):
        return []
    return [name.strip() for name in names if isinstance(name, str) and name.strip()]

def _write_leaderboard_names_file(names):
    """Write the leaderboard name list to a shared file for other processes (e.g. web server)."""
    temp_path = f"{_LEADERBOARD_NAMES_FILE}.{os.getpid()}.tmp"
    try:
        with open(temp_path, "w", encoding="utf-8") as f:
            json.dump(names, f, ensure_ascii=False)
        os.replace(temp_path, _LEADERBOARD_NAMES_FILE)
        return True
    except OSError as e:
        print(f"Warning: could not write leaderboard names file: {e}")
        return False


def _pm_format_score(score):
    """Format a score value: integer if whole, half-point symbol if .5, else 1dp."""
    try:
        f = float(score)
    except (TypeError, ValueError):
        return str(score)
    if f == int(f):
        return str(int(f))
    if abs(f - int(f) - 0.5) < 0.001:
        return f"{int(f)}½"
    return f"{f:.1f}"


def _parse_score_label(text):
    """Parse a score label string (e.g. '3', '3½', '-1', '3.5') back to float."""
    try:
        return float(text.replace('½', '.5'))
    except (ValueError, AttributeError):
        return 0.0


class PlayerColorDialog(QDialog):
    """Color dialog: two target buttons (Background / Text) + one shared embedded picker."""

    _BTN_ACTIVE   = "QPushButton{border:2px solid #91c4f2;border-radius:4px;padding:4px 14px;color:#ddd;}"
    _BTN_INACTIVE = "QPushButton{border:1px solid #555;border-radius:4px;padding:4px 14px;background:#3a3a3a;color:#ddd;}" \
                    "QPushButton:hover{background:#4a4a4a;}"

    def __init__(self, player_name, existing, parent=None):
        super().__init__(parent)
        self.setWindowTitle(f"Colors \u2014 {player_name}")
        self.setModal(True)
        self.setStyleSheet(
            "QDialog{background:#2a2a2a;color:#ddd;}"
            "QLabel{color:#ddd;}"
        )

        self._bg   = QColor(existing.get('bg',   '') or '#1e1e1e')
        self._text = QColor(existing.get('text', '') or '#ffffff')
        self._editing_bg = True   # True = bg is active target

        root = QVBoxLayout(self)
        root.setSpacing(8)
        root.setContentsMargins(12, 12, 12, 12)

        # --- Target selector buttons ---
        sel_row = QHBoxLayout()
        sel_row.setSpacing(6)
        self._bg_btn   = QPushButton("Background")
        self._text_btn = QPushButton("Text")
        self._bg_btn.setAutoDefault(False)
        self._text_btn.setAutoDefault(False)
        self._bg_btn.clicked.connect(lambda: self._set_target(True))
        self._text_btn.clicked.connect(lambda: self._set_target(False))
        sel_row.addWidget(self._bg_btn)
        sel_row.addWidget(self._text_btn)
        sel_row.addStretch()
        root.addLayout(sel_row)

        # --- Embedded color picker ---
        self._picker = QColorDialog(self._bg, self)
        self._picker.setOptions(
            QColorDialog.ColorDialogOption.DontUseNativeDialog |
            QColorDialog.ColorDialogOption.NoButtons
        )
        self._picker.setWindowFlags(Qt.WindowType.Widget)
        self._picker.currentColorChanged.connect(self._on_color_changed)
        root.addWidget(self._picker)

        # --- Live preview ---
        self._preview = QLabel("Preview Text")
        self._preview.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self._preview.setFixedHeight(36)
        root.addWidget(self._preview)

        # --- OK / Cancel ---
        btn_row = QHBoxLayout()
        ok_btn = QPushButton("OK")
        ok_btn.setDefault(True)
        ok_btn.setStyleSheet(
            "QPushButton{background:#3a3a3a;color:#ddd;border:1px solid #555;"
            "border-radius:4px;padding:4px 10px;}"
            "QPushButton:hover{background:#4a4a4a;}"
        )
        ok_btn.clicked.connect(self.accept)
        cancel_btn = QPushButton("Cancel")
        cancel_btn.setAutoDefault(False)
        cancel_btn.setStyleSheet(ok_btn.styleSheet())
        cancel_btn.clicked.connect(self.reject)
        btn_row.addStretch()
        btn_row.addWidget(ok_btn)
        btn_row.addWidget(cancel_btn)
        root.addLayout(btn_row)

        self._refresh_buttons()
        self._refresh_preview()

    def _set_target(self, editing_bg: bool):
        self._editing_bg = editing_bg
        # Block signals so switching target doesn't overwrite the color
        self._picker.blockSignals(True)
        self._picker.setCurrentColor(self._bg if editing_bg else self._text)
        self._picker.blockSignals(False)
        self._refresh_buttons()

    def _on_color_changed(self, color):
        if self._editing_bg:
            self._bg = color
        else:
            self._text = color
        self._refresh_preview()

    def _refresh_buttons(self):
        self._bg_btn.setStyleSheet(
            self._BTN_ACTIVE if self._editing_bg else self._BTN_INACTIVE
        )
        self._bg_btn.setStyleSheet(
            self._bg_btn.styleSheet() +
            f"QPushButton{{background:{self._bg.name()};}}"
        )
        self._text_btn.setStyleSheet(
            self._BTN_ACTIVE if not self._editing_bg else self._BTN_INACTIVE
        )
        self._text_btn.setStyleSheet(
            self._text_btn.styleSheet() +
            f"QPushButton{{background:{self._text.name()};}}"
        )

    def _refresh_preview(self):
        self._preview.setStyleSheet(
            f"background:{self._bg.name()};color:{self._text.name()};"
            f"border-radius:4px;font-size:14px;font-weight:bold;"
        )
        self._refresh_buttons()

    def colors(self):
        return self._bg.name(), self._text.name()


class ScoreHistoryDialog(QDialog):
    """Non-modal window showing the score change history from score_changes.json."""

    _DARK_STYLE = """
        QDialog, QWidget { background:#1e1e1e; color:#ddd; }
        QTableWidget { background:#1e1e1e; color:#ddd; gridline-color:#333;
                        border:none; selection-background-color:#2a3a5a; }
        QHeaderView::section { background:#252525; color:#aaa; border:none;
                               border-bottom:1px solid #333; padding:4px 6px; }
        QScrollBar:vertical { background:#1e1e1e; width:8px; }
        QScrollBar::handle:vertical { background:#444; border-radius:4px; }
        QPushButton { background:#252525; color:#aaa; border:1px solid #444;
                      border-radius:3px; padding:2px 10px; }
        QPushButton:hover { background:#333; color:#fff; border-color:#666; }
    """

    def __init__(self, parent=None):
        super().__init__(parent, Qt.WindowType.Window | Qt.WindowType.WindowCloseButtonHint)
        self.setWindowTitle("Score Change History")
        self.setStyleSheet(self._DARK_STYLE)
        self.resize(500, 420)
        self._build_ui()

    def _build_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(10, 10, 10, 10)
        layout.setSpacing(6)

        # Table
        self._table = QTableWidget()
        self._table.setColumnCount(5)
        self._table.setHorizontalHeaderLabels(["Time", "Player", "Old", "Delta", "New"])
        self._table.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)
        self._table.setSelectionBehavior(QTableWidget.SelectionBehavior.SelectRows)
        self._table.verticalHeader().setVisible(False)
        self._table.horizontalHeader().setStretchLastSection(True)
        self._table.setAlternatingRowColors(False)
        layout.addWidget(self._table)

        # Bottom row: Refresh + Clear
        btn_row = QHBoxLayout()
        btn_row.setSpacing(6)
        refresh_btn = QPushButton("Refresh")
        refresh_btn.clicked.connect(self._load)
        clear_btn = QPushButton("Clear History")
        clear_btn.setStyleSheet(
            "QPushButton{color:#ff8080;border-color:#7a3030;}"
            "QPushButton:hover{background:#2a1010;border-color:#aa5050;color:#ffaaaa;}"
        )
        clear_btn.clicked.connect(self._clear)
        btn_row.addWidget(refresh_btn)
        btn_row.addStretch()
        btn_row.addWidget(clear_btn)
        layout.addLayout(btn_row)

        self._load()

    def _load(self):
        entries = []
        try:
            with open(os.path.join(SCOREBOARD_DATA_DIR, "score_changes.json"), "r", encoding="utf-8") as f:
                for line in f:
                    line = line.strip()
                    if line:
                        try:
                            entries.append(json.loads(line))
                        except Exception:
                            pass
        except FileNotFoundError:
            pass
        except Exception as e:
            print(f"ScoreHistoryDialog load error: {e}")

        self._table.setRowCount(len(entries))
        for row, entry in enumerate(reversed(entries)):
            def cell(text, align=Qt.AlignmentFlag.AlignVCenter | Qt.AlignmentFlag.AlignLeft):
                item = QTableWidgetItem(str(text))
                item.setTextAlignment(align)
                return item

            delta = entry.get("delta", 0)
            delta_str = f"+{delta:g}" if delta >= 0 else f"{delta:g}"
            delta_item = cell(delta_str, Qt.AlignmentFlag.AlignVCenter | Qt.AlignmentFlag.AlignCenter)
            delta_item.setForeground(
                QColor("#66dd88") if delta >= 0 else QColor("#ff7070")
            )

            self._table.setItem(row, 0, cell(entry.get("timestamp", "")))
            self._table.setItem(row, 1, cell(entry.get("player", "")))
            self._table.setItem(row, 2, cell(f"{entry.get('old_score', 0):g}",
                Qt.AlignmentFlag.AlignVCenter | Qt.AlignmentFlag.AlignCenter))
            self._table.setItem(row, 3, delta_item)
            self._table.setItem(row, 4, cell(f"{entry.get('new_score', 0):g}",
                Qt.AlignmentFlag.AlignVCenter | Qt.AlignmentFlag.AlignCenter))

        self._table.resizeColumnsToContents()
        self._table.horizontalHeader().setStretchLastSection(True)

    def _clear(self):
        try:
            open(os.path.join(SCOREBOARD_DATA_DIR, "score_changes.json"), "w", encoding="utf-8").close()
        except Exception as e:
            print(f"ScoreHistoryDialog clear error: {e}")
        self._load()


class PastSessionsDialog(QDialog):
    """Non-modal window showing past sessions grouped as collapsible session headers + player scores."""

    _DARK_STYLE = """
        QDialog, QWidget { background:#1e1e1e; color:#ddd; }
        QTreeWidget { background:#1e1e1e; color:#ddd;
                      border:none; selection-background-color:#2a3a5a;
                      outline:none; }
        QTreeWidget::item { padding:2px 4px; }
        QHeaderView::section { background:#252525; color:#aaa; border:none;
                               border-bottom:1px solid #333; padding:4px 6px; }
        QScrollBar:vertical { background:#1e1e1e; width:8px; }
        QScrollBar::handle:vertical { background:#444; border-radius:4px; }
        QPushButton { background:#252525; color:#aaa; border:1px solid #444;
                      border-radius:3px; padding:2px 10px; }
        QPushButton:hover { background:#333; color:#fff; border-color:#666; }
    """

    def __init__(self, scoreboard_window, parent=None):
        super().__init__(parent, Qt.WindowType.Window | Qt.WindowType.WindowCloseButtonHint)
        self.sb = scoreboard_window
        self.setWindowTitle("Past Sessions")
        self.setStyleSheet(self._DARK_STYLE)
        self.resize(520, 560)
        self._build_ui()

    def _build_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(10, 10, 10, 10)
        layout.setSpacing(6)

        self._tree = QTreeWidget()
        self._tree.setColumnCount(2)
        self._tree.setHeaderHidden(True)
        self._tree.setEditTriggers(QTreeWidget.EditTrigger.NoEditTriggers)
        self._tree.setSelectionBehavior(QTreeWidget.SelectionBehavior.SelectRows)
        self._tree.header().setStretchLastSection(True)
        self._tree.header().setSectionResizeMode(0, QHeaderView.ResizeMode.ResizeToContents)
        self._tree.header().setSectionResizeMode(1, QHeaderView.ResizeMode.Stretch)
        self._tree.setIndentation(20)
        self._tree.setRootIsDecorated(True)
        layout.addWidget(self._tree)

        btn_row = QHBoxLayout()
        self._collapse_btn = QPushButton("Collapse All")
        self._collapse_btn.clicked.connect(self._toggle_collapse)
        refresh_btn = QPushButton("Refresh")
        refresh_btn.clicked.connect(self._load)
        btn_row.addWidget(self._collapse_btn)
        btn_row.addWidget(refresh_btn)
        layout.addLayout(btn_row)

        self._load()

    # ── helpers ───────────────────────────────────────────────────────────

    @staticmethod
    def _fmt_duration(val):
        """Convert a day-fraction float or 'H:MM:SS' string to 'Xh Ym' / 'Ym Zs'.
        Strips surrounding [] if the value is already formatted (e.g. from Google Sheets)."""
        s = str(val).strip()
        if s.startswith("[") and s.endswith("]"):
            return s[1:-1].strip()  # already formatted, just unwrap
        try:
            total_sec = int(round(float(s) * 86400))
            h, rem = divmod(total_sec, 3600)
            m, s = divmod(rem, 60)
            if h:
                return f"{h}h {m:02d}m"
            elif m:
                return f"{m}m {s:02d}s"
            return f"{s}s"
        except (ValueError, TypeError):
            parts = str(val).strip().split(":")
            if len(parts) == 3:
                try:
                    h, m, s = int(parts[0]), int(parts[1]), int(float(parts[2]))
                    if h:
                        return f"{h}h {m:02d}m"
                    elif m:
                        return f"{m}m {s:02d}s"
                    return f"{s}s"
                except Exception:
                    pass
            return s

    @staticmethod
    def _fmt_points(val):
        """Display as int when whole, else one decimal."""
        try:
            f = float(val)
            return str(int(f)) if f == int(f) else f"{f:.1f}"
        except (ValueError, TypeError):
            return str(val)

    @staticmethod
    def _normalize_ampm(s):
        """Replace 'a.m.'/'p.m.' with 'AM'/'PM' for consistent parsing."""
        return re.sub(r'\ba\.m\.', 'AM', re.sub(r'\bp\.m\.', 'PM', s, flags=re.IGNORECASE), flags=re.IGNORECASE)

    @staticmethod
    def _parse_dt(val):
        """Return a datetime object or None.
        Handles both local ISO format and Google Sheets format ('Sat, May 2, 2026 at 11:59 AM')."""
        val = PastSessionsDialog._normalize_ampm(str(val).strip())
        # ISO formats from local JSON
        for fmt in ("%Y-%m-%d %H:%M:%S", "%Y-%m-%d %H:%M"):
            try:
                return datetime.strptime(val, fmt)
            except ValueError:
                pass
        # Locale-independent regex for Google Sheets format: "Sat, May 2, 2026 at 11:59 AM"
        _MONTHS = {"jan":1,"feb":2,"mar":3,"apr":4,"may":5,"jun":6,
                   "jul":7,"aug":8,"sep":9,"oct":10,"nov":11,"dec":12}
        m = re.match(
            r'\w+,\s+(\w+)\s+(\d{1,2}),\s+(\d{4})\s+at\s+(\d{1,2}):(\d{2})\s*(AM|PM)',
            val, re.IGNORECASE)
        if m:
            month = _MONTHS.get(m.group(1).lower()[:3])
            if month:
                hour = int(m.group(4))
                ampm = m.group(6).upper()
                if ampm == "PM" and hour != 12:
                    hour += 12
                elif ampm == "AM" and hour == 12:
                    hour = 0
                try:
                    return datetime(int(m.group(3)), month, int(m.group(2)),
                                    hour, int(m.group(5)))
                except ValueError:
                    pass
        return None

    @classmethod
    def _fmt_date(cls, val):
        """Return 'Weekday, Mon D, YYYY' from a datetime string, via parse or regex fallback."""
        s = str(val).strip()
        dt = cls._parse_dt(s)
        if dt:
            return dt.strftime("%A, %b ") + str(dt.day) + dt.strftime(", %Y")
        # Fallback: extract 'MonthName D, YYYY' or 'MonthName DD, YYYY' (no weekday available)
        m = re.search(r'([A-Za-z]+)\s+(\d{1,2}),?\s+(\d{4})', s)
        if m:
            return f"{m.group(1)} {m.group(2)}, {m.group(3)}"
        return s

    @classmethod
    def _fmt_time(cls, val):
        """Return 'H:MM AM/PM' from a datetime or bare time string.
        Strips a leading 'to ' prefix (Google Sheets end-time format).
        Falls back to extracting a bare time pattern from the raw string."""
        s = str(val).strip()
        if s.lower().startswith("to "):
            s = s[3:].strip()
        s = cls._normalize_ampm(s)
        dt = cls._parse_dt(s)
        if dt:
            return dt.strftime("%I:%M %p").lstrip("0")
        # Fallback: extract 'H:MM AM/PM' from the string (handles already-formatted values)
        m = re.search(r'(\d{1,2}:\d{2}\s*(?:AM|PM))', s, re.IGNORECASE)
        if m:
            return m.group(1).strip()
        return s

    # ── data loading ──────────────────────────────────────────────────────

    def _toggle_collapse(self):
        root = self._tree.invisibleRootItem()
        n = root.childCount()
        if not n:
            return
        # If any top-level item is expanded, collapse all; otherwise expand all
        any_expanded = any(root.child(i).isExpanded() for i in range(n))
        for i in range(n):
            root.child(i).setExpanded(not any_expanded)
        self._collapse_btn.setText("Expand All" if any_expanded else "Collapse All")

    def _load(self):
        self._tree.clear()
        sheet = self.sb.past_sessions_sheet
        if not sheet:
            self._tree.addTopLevelItem(QTreeWidgetItem(["No past sessions sheet available.", ""]))
            return

        try:
            rows = sheet.get_all_values()
        except Exception as e:
            self._tree.addTopLevelItem(QTreeWidgetItem([f"Error loading: {e}", ""]))
            return

        if not rows or len(rows) < 2:
            self._tree.addTopLevelItem(QTreeWidgetItem(["No sessions recorded yet.", ""]))
            return

        headers = [str(h).strip().upper() for h in rows[0]]

        def _col(name, fallback):
            # Match exact name or header that starts with name followed by space/punctuation
            for i, h in enumerate(headers):
                if h == name or h.startswith(name + " ") or h.startswith(name + "("):
                    return i
            return fallback

        host_col   = _col("HOST",   None)
        start_col  = _col("START",  0 if host_col is None else 1)
        end_col    = _col("END",    1 if host_col is None else 2)
        time_col   = _col("TIME",   2 if host_col is None else 3)
        points_col = _col("POINTS", 3 if host_col is None else 4)
        player_col = _col("PLAYER", 4 if host_col is None else 5)

        def _get(row, col):
            return str(row[col]).strip() if col is not None and col < len(row) else ""

        # Group rows by (host, start, end) preserving encounter order
        sessions: dict = {}
        session_order: list = []
        for row in rows[1:]:
            if not any(str(c).strip() for c in row):
                continue
            host  = _get(row, host_col)
            start = _get(row, start_col)
            end   = _get(row, end_col)
            dur   = _get(row, time_col)
            key   = (host, start, end)
            if key not in sessions:
                sessions[key] = {"host": host, "start": start, "end": end,
                                 "dur": dur, "players": []}
                session_order.append(key)
            player = _get(row, player_col)
            pts    = _get(row, points_col)
            if player:
                sessions[key]["players"].append((player, pts))

        # Sort sessions newest first
        def _session_sort_key(key):
            dt = self._parse_dt(sessions[key]["start"])
            return dt if dt is not None else datetime.min
        session_order.sort(key=_session_sort_key, reverse=True)

        session_bg  = QColor("#2b2b3d")
        session_fg  = QColor("#b8d0ff")
        info_fg     = QColor("#8899bb")
        col_hdr_fg  = QColor("#666")
        no_select   = ~Qt.ItemFlag.ItemIsSelectable

        def _info_row(text):
            item = QTreeWidgetItem([text, ""])
            item.setForeground(0, info_fg)
            item.setForeground(1, info_fg)
            item.setFlags(item.flags() & no_select)
            return item

        for key in session_order:
            info   = sessions[key]
            host_s = info["host"]
            date_s = self._fmt_date(info["start"])
            t_start = self._fmt_time(info["start"])
            t_end   = self._fmt_time(info["end"])
            dur_s   = self._fmt_duration(info["dur"])
            has_host = bool(host_s and host_s.lower() not in ("", "unknown"))

            header_text = date_s

            sess_item = QTreeWidgetItem([header_text, ""])
            sess_item.setBackground(0, session_bg)
            sess_item.setBackground(1, session_bg)
            sess_item.setForeground(0, session_fg)
            bold_f = sess_item.font(0)
            bold_f.setBold(True)
            sess_item.setFont(0, bold_f)
            sess_item.setFlags(sess_item.flags() & no_select)
            self._tree.addTopLevelItem(sess_item)
            # Span header across both columns so col 0 width is not inflated
            top_idx = self._tree.topLevelItemCount() - 1
            self._tree.setFirstColumnSpanned(top_idx, QModelIndex(), True)
            parent_idx = self._tree.indexFromItem(sess_item)

            # Multi-line info rows inside the collapsible
            if has_host:
                sess_item.addChild(_info_row(f"  Host: {host_s}"))
                self._tree.setFirstColumnSpanned(sess_item.childCount() - 1, parent_idx, True)
            sess_item.addChild(_info_row(f"  {t_start} to {t_end}  {dur_s}"))
            self._tree.setFirstColumnSpanned(sess_item.childCount() - 1, parent_idx, True)

            # Column sub-header
            col_header = QTreeWidgetItem(["  Pts", "  Player"])
            col_header.setForeground(0, col_hdr_fg)
            col_header.setForeground(1, col_hdr_fg)
            col_hdr_f = col_header.font(0)
            col_hdr_f.setItalic(True)
            col_header.setFont(0, col_hdr_f)
            col_header.setFont(1, col_hdr_f)
            col_header.setFlags(col_header.flags() & no_select)
            sess_item.addChild(col_header)

            for player, pts in info["players"]:
                child = QTreeWidgetItem([self._fmt_points(pts), "  " + player])
                child.setTextAlignment(0, Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter)
                sess_item.addChild(child)

            sess_item.setExpanded(True)

        self._collapse_btn.setText("Collapse All")
        self._tree.header().resizeSections(QHeaderView.ResizeMode.ResizeToContents)


class PlayerManagerDialog(QDialog):
    """Non-modal window for editing player names and adjusting scores."""

    _teams_fetched             = pyqtSignal(object, list)
    _DARK_STYLE = """
        PlayerManagerDialog, QWidget {
            background-color: #1e1e1e;
            color: #e0e0e0;
        }
        QLineEdit {
            background-color: #2a2a2a;
            color: #e0e0e0;
            border: 1px solid #444;
            border-radius: 3px;
            padding: 2px 6px;
        }
        QLineEdit:focus { border: 1px solid #777; }
        QLineEdit[invalid="true"] { background-color: #5a2020; border: 1px solid #a44; }
        QPushButton {
            background-color: #303030;
            color: #e0e0e0;
            border: 1px solid #555;
            border-radius: 3px;
            padding: 3px 8px;
        }
        QPushButton:hover  { background-color: #404040; }
        QPushButton:pressed { background-color: #202020; }
        QScrollArea { border: none; background: transparent; }
        QScrollBar:vertical {
            background: #1e1e1e; width: 8px; margin: 0;
        }
        QScrollBar::handle:vertical {
            background: #444; border-radius: 4px; min-height: 20px;
        }
        QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical { height: 0; }
    """

    def __init__(self, scoreboard_window):
        super().__init__(None)
        self.sb = scoreboard_window
        self._keep_on_top = bool(self.sb.config['style'].get('control_panel_on_top', {}).get('selected', False))
        self._apply_window_flags()
        self.setAttribute(Qt.WidgetAttribute.WA_DeleteOnClose)
        self.setWindowTitle("Scoreboard Control Panel")
        self.setModal(False)
        self._scale = scoreboard_window.config['style'].get('control_panel_scale', {}).get('selected', 100) / 100.0
        self._base_row_h   = 34
        self._base_font_s  = 10
        self._base_score_f = 11
        self._base_btn_h   = 24
        self._base_btn_w   = int(scoreboard_window.config['style'].get('delta_button_width', {}).get('selected', 32))
        self._base_score_w = int(scoreboard_window.config['style'].get('score_column_width', {}).get('selected', 52))
        self._base_name_w  = int(scoreboard_window.config['style'].get('name_column_width', {}).get('selected', 80))
        self._base_add_h   = 26
        cp_width = int(scoreboard_window.config['style'].get('control_panel_width', {}).get('selected', 420))
        self.resize(max(200, cp_width), 480)
        self.setStyleSheet(self._DARK_STYLE)

        self._row_frames  = {}
        self._score_labels = {}
        self._optimistic_scores = {}  # name -> float; overrides sheet data until confirmed
        self._optimistic_added   = set()  # names added locally, awaiting sheet confirmation
        self._optimistic_removed = set()  # names removed locally, awaiting sheet confirmation
        self._pending_deltas = {}   # name -> accumulated uncommitted float
        self._pending_timers = {}   # name -> per-player QTimer
        self._pending_labels = {}   # name -> preview QLabel
        self._global_timer   = None  # shared timer for delay_together mode
        self._timer_deadlines = {}  # name -> deadline ms (QElapsedTimer-based via time.monotonic)
        self._global_deadline = None  # deadline ms for global timer
        self._submit_btn_ref  = None  # weak ref to submit button for countdown
        self._countdown_timer = None  # QTimer ticking at 100ms to update submit label
        self._delay_together = bool(scoreboard_window.config['style'].get('delta_delay_together', {}).get('selected', False))
        self._auto_send      = bool(scoreboard_window.config['style'].get('delta_auto_send', {}).get('selected', True))

        # The scoreboard refreshes the shared player history independently.
        self._name_completer_model = QStringListModel(self)
        self._name_completer_model.setStringList(self.sb._pm_cached_leaderboard_names)
        self._cached_team_names: list = list(getattr(self.sb, '_pm_cached_team_names', []) or [])
        self._team_names_model = QStringListModel(self)
        self._teams_fetched.connect(self._on_teams_fetched)
        if not self._cached_team_names:
            threading.Thread(target=self._fetch_team_names, daemon=True).start()

        # Persistent outer layout — never recreated
        self._outer_layout = QVBoxLayout(self)
        self._outer_layout.setContentsMargins(0, 0, 0, 0)
        self._outer_layout.setSpacing(0)
        self._content_widget = None

        self._init_ui()
        self._refresh_players()

        self._refresh_timer = QTimer(self)
        self._refresh_timer.timeout.connect(self._refresh_players)
        self._refresh_timer.start(3000)

    def _apply_window_flags(self):
        flags = (
            Qt.WindowType.Window |
            Qt.WindowType.WindowCloseButtonHint |
            Qt.WindowType.WindowMinimizeButtonHint
        )
        if self._keep_on_top:
            flags |= Qt.WindowType.WindowStaysOnTopHint
        self.setWindowFlags(flags)

    def _set_keep_on_top(self, checked):
        checked = bool(checked)
        self._keep_on_top = checked
        self.sb.config.setdefault('style', {}).setdefault('control_panel_on_top', {'selected': False})['selected'] = checked
        self._apply_window_flags()
        self.show()
        self.raise_()
        self.activateWindow()
        self.sb.save_config()

    # ------------------------------------------------------------------
    # UI construction
    # ------------------------------------------------------------------

    def _s(self, base):
        """Scale a pixel dimension by the current scale factor."""
        return max(1, int(base * self._scale))

    def _sf(self, base_pt):
        """Scale a font point size."""
        return max(6, int(base_pt * self._scale))

    def _make_sort_button(self):
        """Small header button showing the active sort code; opens a mode menu."""
        btn = QPushButton()
        btn.setFont(QFont("Segoe UI", self._sf(7), QFont.Weight.Bold))
        btn.setFixedHeight(self._s(16))
        btn.setFixedWidth(self._s(26))
        btn.setAutoDefault(False)
        btn.setDefault(False)
        btn.setCursor(Qt.CursorShape.PointingHandCursor)
        btn.setStyleSheet(
            "QPushButton{padding:0;color:#888;border:1px solid #444;border-radius:3px;"
            "background:#252525;letter-spacing:1px;}"
            "QPushButton:hover{color:#fff;border-color:#666;}"
            "QPushButton::menu-indicator{width:0;}"
        )
        menu = QMenu(btn)
        self._sort_actions = {}
        for mode, code, label in self._SORT_MODES:
            act = menu.addAction(f"{code}   {label}")
            act.setCheckable(True)
            act.triggered.connect(lambda _=False, m=mode: self._set_player_sort(m))
            self._sort_actions[mode] = act

        def _sync_checks():
            cur = self._player_sort_mode()
            for m, a in self._sort_actions.items():
                a.setChecked(m == cur)
        menu.aboutToShow.connect(_sync_checks)

        btn.setMenu(menu)
        self._sort_btn = btn
        self._update_sort_button()
        return btn

    def _update_sort_button(self):
        """Refresh the header button's code + tooltip from the saved mode."""
        btn = getattr(self, '_sort_btn', None)
        if btn is None:
            return
        mode = self._player_sort_mode()
        code, label = next(((c, l) for m, c, l in self._SORT_MODES if m == mode), ("AD", "Added order"))
        btn.setText(code)
        btn.setToolTip(f"Sort players — currently {label}. Click to change.")

    def _set_player_sort(self, mode):
        """Persist a new sort mode and re-order the visible player list."""
        if mode not in {m for m, _, _ in self._SORT_MODES}:
            return
        self.sb.config.setdefault('style', {}).setdefault('player_sort', {'selected': 'added'})['selected'] = mode
        self.sb.save_config()
        self._update_sort_button()
        self._refresh_players()

    def _init_ui(self):
        # Swap out old content widget so everything rebuilds at new scale
        if self._content_widget is not None:
            self._outer_layout.removeWidget(self._content_widget)
            self._content_widget.deleteLater()

        self._content_widget = QWidget()
        root = QVBoxLayout(self._content_widget)
        root.setContentsMargins(12, 10, 12, 10)
        root.setSpacing(6)

        # ---- Toolbar: TOGETHER / AUTO / SUBMIT ----
        def _tog_btn(label, checked, tooltip):
            b = QPushButton(label)
            b.setCheckable(True)
            b.setChecked(checked)
            b.setFont(QFont("Segoe UI Emoji", self._sf(9), QFont.Weight.Bold))
            b.setFixedHeight(self._s(20))
            b.setFixedWidth(self._s(24))
            b.setAutoDefault(False)
            b.setDefault(False)
            b.setToolTip(tooltip)
            b.setStyleSheet(
                "QPushButton{padding:0;color:#888;border:1px solid #444;border-radius:3px;"
                "background:#252525;letter-spacing:1px;}"
                "QPushButton:checked{color:#66dd88;border-color:#44aa60;background:#1a3022;}"
                "QPushButton:hover{border-color:#666;}"
            )
            return b

        self._pin_btn = _tog_btn(
            "📌", self._keep_on_top,
            "Keep this control panel above other windows."
        )
        self._pin_btn.clicked.connect(self._set_keep_on_top)

        self._together_btn = _tog_btn(
            "⧉", self._delay_together,
            "All players share one timer — any delta press resets it for everyone."
        )
        self._auto_btn = _tog_btn(
            "⚡", self._auto_send,
            "Scores send automatically after the delay. Turn off to batch manually."
        )
        settings_btn = QPushButton("⚙")
        settings_btn.setFont(QFont("Segoe UI", self._sf(9)))
        settings_btn.setFixedHeight(self._s(20))
        settings_btn.setFixedWidth(self._s(24))
        settings_btn.setAutoDefault(False)
        settings_btn.setDefault(False)
        settings_btn.setToolTip("Open scoreboard settings.")
        settings_btn.setStyleSheet(
            "QPushButton{padding:0;color:#aaa;border:1px solid #444;border-radius:3px;background:#252525;}"
            "QPushButton:hover{color:#fff;border-color:#666;background:#333;}"
            "QPushButton:pressed{background:#1a1a1a;}"
        )
        settings_btn.clicked.connect(lambda: self.sb.show_config_popup())

        history_btn = QPushButton("📋")
        history_btn.setFont(QFont("Segoe UI", self._sf(9)))
        history_btn.setFixedHeight(self._s(20))
        history_btn.setFixedWidth(self._s(24))
        history_btn.setAutoDefault(False)
        history_btn.setDefault(False)
        history_btn.setToolTip("View score change history.")
        history_btn.setStyleSheet(
            "QPushButton{padding:0;color:#aaa;border:1px solid #444;border-radius:3px;background:#252525;}"
            "QPushButton:hover{color:#fff;border-color:#666;background:#333;}"
            "QPushButton:pressed{background:#1a1a1a;}"
        )
        history_btn.clicked.connect(self._open_history)

        past_btn = QPushButton("🏆")
        past_btn.setFont(QFont("Segoe UI", self._sf(9)))
        past_btn.setFixedHeight(self._s(20))
        past_btn.setFixedWidth(self._s(24))
        past_btn.setAutoDefault(False)
        past_btn.setDefault(False)
        past_btn.setToolTip("View past sessions.")
        past_btn.setStyleSheet(
            "QPushButton{padding:0;color:#aaa;border:1px solid #444;border-radius:3px;background:#252525;}"
            "QPushButton:hover{color:#fff;border-color:#666;background:#333;}"
            "QPushButton:pressed{background:#1a1a1a;}"
        )
        past_btn.clicked.connect(self._open_past_sessions)

        submit_btn = QPushButton("SUBMIT")
        submit_btn.setFont(QFont("Segoe UI", self._sf(7), QFont.Weight.Bold))
        submit_btn.setFixedHeight(self._s(20))
        submit_btn.setAutoDefault(False)
        submit_btn.setDefault(False)
        submit_btn.setToolTip("Send all pending score changes immediately.")
        submit_btn.setStyleSheet(
            "QPushButton{padding:0 6px;color:#88aaff;border:1px solid #3355aa;border-radius:3px;"
            "background:#1a2040;letter-spacing:1px;}"
            "QPushButton:hover{background:#253060;border-color:#4466cc;}"
            "QPushButton:pressed{background:#0f1830;}"
        )
        submit_btn.clicked.connect(self._flush_all_pending)
        self._submit_btn_ref = submit_btn
        self._together_btn.clicked.connect(self._set_together)
        self._auto_btn.clicked.connect(self._set_auto_send)

        clear_all_btn = QPushButton("🗑")
        clear_all_btn.setFont(QFont("Segoe UI Emoji", self._sf(9), QFont.Weight.Bold))
        clear_all_btn.setFixedHeight(self._s(20))
        clear_all_btn.setFixedWidth(self._s(24))
        clear_all_btn.setAutoDefault(False)
        clear_all_btn.setDefault(False)
        clear_all_btn.setToolTip("Remove all players from the scoreboard.")
        clear_all_btn.setStyleSheet(
            "QPushButton{padding:0;color:#cc6666;border:1px solid #7a2222;border-radius:3px;"
            "background:#2a1010;letter-spacing:1px;}"
            "QPushButton:hover{background:#3a1515;border-color:#aa3333;}"
            "QPushButton:pressed{background:#1a0808;}"
        )
        clear_all_btn.clicked.connect(self._clear_all_players)

        archive_btn = QPushButton("ARCHIVE")
        archive_btn.setFont(QFont("Segoe UI", self._sf(7), QFont.Weight.Bold))
        archive_btn.setFixedHeight(self._s(20))
        archive_btn.setAutoDefault(False)
        archive_btn.setDefault(False)
        archive_btn.setToolTip("Archive current Data rows to Past Sessions and clear Data. Host comes from Settings > Scoreboard Control Panel.")
        archive_btn.setStyleSheet(
            "QPushButton{padding:0 8px;color:#ffd38a;border:1px solid #9a6a22;border-radius:3px;"
            "background:#3a2a10;letter-spacing:1px;}"
            "QPushButton:hover{background:#4a3515;border-color:#bb8a33;}"
            "QPushButton:pressed{background:#2a1d0a;}"
        )
        archive_btn.clicked.connect(self._archive_session)

        toolbar = QHBoxLayout()
        toolbar.setContentsMargins(0, 0, 0, 2)
        toolbar.setSpacing(self._s(4))
        toolbar.addWidget(self._pin_btn)
        toolbar.addWidget(self._auto_btn)
        toolbar.addWidget(self._together_btn)
        toolbar.addWidget(clear_all_btn)
        toolbar.addWidget(archive_btn)
        toolbar.addWidget(history_btn)
        toolbar.addWidget(past_btn)
        toolbar.addWidget(settings_btn)
        toolbar.addStretch()
        toolbar.addWidget(submit_btn)
        self._toolbar_widget = QWidget()
        self._toolbar_widget.setLayout(toolbar)
        show_toolbar = bool(self.sb.config['style'].get('cp_show_toolbar', {}).get('selected', True))
        self._toolbar_widget.setVisible(show_toolbar)
        root.addWidget(self._toolbar_widget)

        # Column header labels — order and sizing must mirror _build_row
        delta_str = self.sb.config['style'].get('delta_buttons', {}).get('selected', '-1,+1,+2,+3')
        def _valid_delta(p):
            try: float(p.strip()); return bool(p.strip())
            except ValueError: return False
        n_deltas = max(1, len([p for p in delta_str.split(',') if _valid_delta(p)]))
        adjust_hdr_w = n_deltas * self._s(self._base_btn_w) + max(0, n_deltas - 1) * 2

        col_hdr = QHBoxLayout()
        col_hdr.setContentsMargins(self._s(4), 0, self._s(4), 0)
        col_hdr.setSpacing(self._s(4))

        def _hdr_label(txt, align, fixed_w):
            lbl = QLabel(txt)
            lbl.setFont(QFont("Segoe UI", self._sf(7)))
            lbl.setStyleSheet("color: #555; background: transparent;")
            lbl.setAlignment(align)
            if fixed_w is not None:
                lbl.setFixedWidth(fixed_w)
            return lbl

        col_hdr.addWidget(_hdr_label("ADJUST", Qt.AlignmentFlag.AlignLeft, adjust_hdr_w))
        col_hdr.addWidget(_hdr_label("SCORE", Qt.AlignmentFlag.AlignRight, self._s(self._base_score_w)))
        col_hdr.addWidget(_hdr_label("PLAYER", Qt.AlignmentFlag.AlignLeft, None))
        col_hdr.addWidget(self._make_sort_button())
        col_hdr.addStretch(1)
        col_hdr.addWidget(_hdr_label("", Qt.AlignmentFlag.AlignCenter, self._s(22)))
        root.addLayout(col_hdr)

        # Scroll area – player rows
        self._scroll = QScrollArea()
        self._scroll.setWidgetResizable(True)
        self._scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        self._scroll.setStyleSheet("background: transparent;")

        self._list_widget = QWidget()
        self._list_widget.setStyleSheet("background: transparent;")
        self._list_layout = QVBoxLayout(self._list_widget)
        self._list_layout.setContentsMargins(0, 0, 0, 0)
        self._list_layout.setSpacing(max(2, self._s(3)))
        self._list_layout.addStretch()

        self._scroll.setWidget(self._list_widget)
        root.addWidget(self._scroll, 1)

        # Bottom separator
        sep2 = QFrame()
        sep2.setFrameShape(QFrame.Shape.HLine)
        sep2.setStyleSheet("background: #333; max-height: 1px; border: none;")
        root.addWidget(sep2)

        # Add-player section
        add_row = QHBoxLayout()
        add_row.setSpacing(6)

        self._new_name = QLineEdit()
        self._new_name.setPlaceholderText("Player name")
        self._new_name.setFont(QFont("Segoe UI", self._sf(self._base_font_s)))
        self._new_name.setFixedHeight(self._s(self._base_add_h))
        self._name_completer = QCompleter(self._name_completer_model, self._new_name)
        self._name_completer.setCaseSensitivity(Qt.CaseSensitivity.CaseInsensitive)
        self._name_completer.setFilterMode(Qt.MatchFlag.MatchContains)
        self._name_completer.setCompletionMode(QCompleter.CompletionMode.PopupCompletion)
        self._new_name.setCompleter(self._name_completer)

        add_btn = QPushButton("＋ Add")
        add_btn.setFont(QFont("Segoe UI", self._sf(self._base_font_s)))
        add_btn.setFixedHeight(self._s(self._base_add_h))
        add_btn.setFixedWidth(self._s(72))
        add_btn.setAutoDefault(False)
        add_btn.setDefault(False)
        add_btn.clicked.connect(self._add_player)
        self._new_name.returnPressed.connect(self._add_player)

        add_row.addWidget(self._new_name, 1)
        add_row.addWidget(self._autocomplete_dropdown(self._new_name, "Show all players"))
        add_row.addWidget(add_btn)
        root.addLayout(add_row)

        self._outer_layout.addWidget(self._content_widget)

    def _autocomplete_dropdown(self, edit, tooltip):
        arrow_btn = QToolButton()
        arrow_btn.setText("▾")
        arrow_btn.setFixedHeight(self._s(self._base_add_h))
        arrow_btn.setFixedWidth(self._s(22))
        arrow_btn.setAutoRaise(True)
        arrow_btn.setStyleSheet("QToolButton { color:#888; font-size:11px; border:1px solid #444; border-radius:3px; background:#2a2a2a; } QToolButton:hover { color:#ccc; background:#333; }")
        arrow_btn.setToolTip(tooltip)

        def show_all():
            edit.setFocus()
            completer = edit.completer()
            completer.setCompletionPrefix("")
            completer.complete()

        arrow_btn.clicked.connect(show_all)
        return arrow_btn

    # ------------------------------------------------------------------
    # Data helpers
    # ------------------------------------------------------------------

    def _get_current_players(self):
        """Return list of (name, score) from the live cached_data."""
        cd = self.sb.cached_data
        if not cd or len(cd) < 3:
            return []
        display_data = cd[1:]          # skip rules row
        headers = [h.upper() for h in (display_data[0] if display_data else [])]
        score_col = headers.index("POINTS") if "POINTS" in headers else 0
        name_col  = headers.index("PLAYER") if "PLAYER" in headers else 1
        result = []
        for row in display_data[1:]:
            if len(row) > max(score_col, name_col):
                name = row[name_col].strip() if row[name_col] else ""
                if not name:
                    continue
                try:
                    score = float(row[score_col]) if row[score_col] else 0.0
                except (ValueError, TypeError):
                    score = 0.0
                result.append((name, score))
        return result

    def _get_player_teams(self):
        """Read player team assignments from the current scoreboard rows."""
        data = self.sb.cached_data
        if not data or len(data) < 3:
            return {}
        headers = [str(header or "").strip().upper() for header in data[1]]
        if "TEAM" not in headers:
            return {}
        team_col = headers.index("TEAM")
        name_col = headers.index("PLAYER") if "PLAYER" in headers else 1
        last_col = max(name_col, team_col)
        teams = {}
        for row in data[2:]:
            if len(row) <= last_col:
                continue
            name = str(row[name_col] or "").strip()
            team = str(row[team_col] or "").strip()
            if name and team:
                teams[name] = team
        return teams

    def _update_team_names(self, player_teams):
        names = dict.fromkeys([*self._cached_team_names, *player_teams.values()])
        self._team_names_model.setStringList(sorted(names, key=str.casefold))

    # ------------------------------------------------------------------
    # Player list rebuild
    # ------------------------------------------------------------------

    # Sort modes: short code shown on the header button -> full menu label
    _SORT_MODES = [
        ("added",  "AD", "Added order"),
        ("points", "PT", "Points (high → low)"),
        ("az",     "AZ", "A → Z"),
    ]

    def _player_sort_mode(self):
        mode = self.sb.config['style'].get('player_sort', {}).get('selected', 'points')
        return mode if mode in {m for m, _, _ in self._SORT_MODES} else 'added'

    def _sort_players(self, players):
        """Order the (name, score) list per the saved player_sort mode.

        'added' preserves the incoming sheet/insertion order.
        """
        mode = self._player_sort_mode()
        if mode == 'points':
            return sorted(players, key=lambda ns: (-ns[1], ns[0].lower()))
        if mode == 'az':
            return sorted(players, key=lambda ns: ns[0].lower())
        return players

    def _refresh_players(self):
        """Compare live data with current rows, update scores; rebuild if players changed."""
        players = self._get_current_players()
        sheet_names = {n for n, _ in players}

        # Confirm optimistic adds now present in the sheet
        self._optimistic_added -= sheet_names
        # Confirm optimistic removes now gone from the sheet
        self._optimistic_removed &= sheet_names

        # Build the effective player list:
        # sheet minus removed, plus any locally-added ghosts not yet in sheet
        filtered = [(n, s) for n, s in players if n not in self._optimistic_removed]
        present = {n for n, _ in filtered}
        for name in self._optimistic_added:
            if name not in present:
                filtered.append((name, 0.0))

        filtered = self._sort_players(filtered)
        live_names = [name for name, _ in filtered]

        # If roster matches, just update score labels in place
        if live_names == list(self._row_frames.keys()):
            for name, score in filtered:
                if name in self._optimistic_added:
                    continue  # ghost row — no sheet score yet
                if name in self._score_labels:
                    if name in self._optimistic_scores:
                        if self._optimistic_scores[name] == score:
                            del self._optimistic_scores[name]
                    else:
                        self._score_labels[name].setText(_pm_format_score(score))
            return

        # Roster changed – full rebuild
        self._row_frames.clear()
        self._score_labels.clear()
        self._optimistic_scores.clear()

        while self._list_layout.count() > 1:
            item = self._list_layout.takeAt(0)
            w = item.widget()
            if w:
                w.deleteLater()

        if not filtered:
            return

        for name, score in filtered:
            row_w = self._build_row(name, score)
            self._list_layout.insertWidget(
                self._list_layout.count() - 1, row_w
            )

    def _build_row(self, name, score):
        """Create one player row widget."""
        frame = QFrame()
        frame.setStyleSheet("""
            QFrame {
                background-color: #252525;
                border: 1px solid #2e2e2e;
                border-radius: 4px;
            }
            QFrame:hover { border-color: #444; }
        """)
        frame.setFixedHeight(self._s(self._base_row_h))

        layout = QHBoxLayout(frame)
        layout.setContentsMargins(self._s(4), 1, self._s(4), 1)
        layout.setSpacing(self._s(4))

        # --- Delta buttons FIRST (in a tight sub-container) ---
        delta_str = self.sb.config['style'].get('delta_buttons', {}).get('selected', '-1,+1,+2,+3')
        delta_items = []
        for part in delta_str.split(','):
            p = part.strip()
            if not p:
                continue
            try:
                val = float(p)
                label = f"+{val:g}" if val > 0 else f"{val:g}"
                delta_items.append((label, val))
            except ValueError:
                continue
        if not delta_items:
            delta_items = [("-1", -1.0), ("+1", 1.0)]

        # Placeholder so name_lbl can be referenced in button closures before it's created
        name_lbl_holder = [None]

        delta_container = QWidget()
        delta_container.setAttribute(Qt.WidgetAttribute.WA_TransparentForMouseEvents, False)
        delta_layout = QHBoxLayout(delta_container)
        delta_layout.setContentsMargins(0, 0, 0, 0)
        delta_layout.setSpacing(2)
        for btn_text, delta in delta_items:
            btn = QPushButton(btn_text)
            btn.setFixedSize(self._s(self._base_btn_w), self._s(self._base_btn_h))
            btn.setFont(QFont("Segoe UI", self._sf(8), QFont.Weight.Bold))
            if delta < 0:
                btn.setStyleSheet(
                    "QPushButton{padding:0;margin:0;background:#5a1f1f;color:#ff8080;"
                    "border:1px solid #7a3030;border-radius:3px;}"
                    "QPushButton:hover{background:#7a2828;border-color:#cc5555;}"
                    "QPushButton:pressed{background:#3a1010;}"
                )
            else:
                btn.setStyleSheet(
                    "QPushButton{padding:0;margin:0;background:#1f4a2a;color:#66dd88;"
                    "border:1px solid #2e6e3e;border-radius:3px;}"
                    "QPushButton:hover{background:#286638;border-color:#44aa60;}"
                    "QPushButton:pressed{background:#103020;}"
                )
            btn.setAutoDefault(False)
            btn.setDefault(False)
            btn.clicked.connect(lambda _, holder=name_lbl_holder, d=delta:
                self._queue_delta(holder[0].text(), d) if holder[0] else None)
            delta_layout.addWidget(btn)
        layout.addWidget(delta_container)

        # --- Score: click to edit inline ---
        _score_font = self.sb.config['style'].get('score_font', {}).get('selected', 'Consolas')
        score_lbl = QLabel(_pm_format_score(score))
        score_lbl.setFont(QFont(_score_font, self._sf(self._base_score_f), QFont.Weight.Bold))
        score_lbl.setStyleSheet("color: #d0d0d0; background: transparent;")
        score_lbl.setAlignment(Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter)
        score_lbl.setFixedWidth(self._s(self._base_score_w))
        score_lbl.setCursor(Qt.CursorShape.IBeamCursor)
        score_lbl.setToolTip("Click to set score")

        score_edit = QLineEdit()
        score_edit.setFont(QFont(_score_font, self._sf(self._base_score_f), QFont.Weight.Bold))
        score_edit.setFixedWidth(self._s(self._base_score_w + 8))
        score_edit.setFixedHeight(self._s(self._base_btn_h))
        score_edit.setAlignment(Qt.AlignmentFlag.AlignRight)
        score_edit.hide()

        # --- Name: click to edit inline ---
        name_lbl = QLabel(name)
        name_lbl.setFont(QFont(_score_font, self._sf(self._base_font_s)))
        name_lbl.setStyleSheet("background: transparent;")
        name_lbl.setCursor(Qt.CursorShape.IBeamCursor)
        name_lbl.setToolTip("Click to rename")
        name_lbl.setMinimumWidth(self._s(self._base_name_w))
        name_lbl_holder[0] = name_lbl

        name_edit = QLineEdit()
        name_edit.setFont(QFont(_score_font, self._sf(self._base_font_s)))
        name_edit.setFixedHeight(self._s(self._base_btn_h))
        name_edit.setMinimumWidth(self._s(self._base_name_w))
        name_edit.hide()

        def _start_name_edit(lbl=name_lbl, edit=name_edit):
            edit.setText(lbl.text())
            lbl.hide()
            edit.show()
            edit.selectAll()
            edit.setFocus()

        def _commit_name(lbl=name_lbl, edit=name_edit):
            if not edit.isVisible():
                return
            new = edit.text().strip()
            edit.hide()
            lbl.show()
            if not new or new == lbl.text():
                return
            old = lbl.text()
            lbl.setText(new)
            if old in self._row_frames:
                self._row_frames[new] = self._row_frames.pop(old)
            if old in self._score_labels:
                self._score_labels[new] = self._score_labels.pop(old)
            if old in self._pending_deltas:
                self._pending_deltas[new] = self._pending_deltas.pop(old)
            if old in self._pending_labels:
                self._pending_labels[new] = self._pending_labels.pop(old)
            if old in self._pending_timers:
                timer = self._pending_timers.pop(old)
                timer.timeout.disconnect()
                timer.timeout.connect(lambda n=new: self._commit_pending(n))
                self._pending_timers[new] = timer
            if old in self._optimistic_scores:
                self._optimistic_scores[new] = self._optimistic_scores.pop(old)
            self.sb.command_signal.execute.emit("transfer_player_name", (old, new))
            threading.Thread(
                target=self.sb.rename_player_on_sheet,
                args=(old, new), daemon=True
            ).start()

        def _start_score_edit(lbl=score_lbl, edit=score_edit):
            edit.setText(lbl.text().replace('½', '.5'))
            lbl.hide()
            edit.show()
            edit.selectAll()
            edit.setFocus()

        def _commit_score(lbl=score_lbl, edit=score_edit):
            if not edit.isVisible():
                return
            text = edit.text().strip()
            edit.hide()
            lbl.show()
            if not text:
                return
            try:
                target = float(text)
            except ValueError:
                self._flash_invalid(edit)
                return
            lbl.setText(_pm_format_score(target))
            self._optimistic_scores[name_lbl.text()] = target
            threading.Thread(
                target=self.sb.set_absolute_score_on_sheet,
                args=(name_lbl.text(), target), daemon=True
            ).start()

        score_lbl.mousePressEvent = lambda e, fn=_start_score_edit: fn()
        score_edit.editingFinished.connect(_commit_score)
        name_lbl.mousePressEvent = lambda e, fn=_start_name_edit: fn()
        name_edit.editingFinished.connect(_commit_name)

        # --- Pending delta preview ---
        pending_lbl = QLabel("")
        pending_lbl.setFont(QFont("Consolas", self._sf(8), QFont.Weight.Bold))
        pending_lbl.setStyleSheet("color: #f0c040; background: transparent;")
        pending_lbl.setAlignment(Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignVCenter)
        pending_lbl.hide()
        self._pending_labels[name] = pending_lbl

        layout.addWidget(score_lbl)
        layout.addWidget(score_edit)
        layout.addWidget(pending_lbl)
        layout.addWidget(name_lbl, 1)
        layout.addWidget(name_edit, 1)

        # --- Options menu button ---
        menu_btn = QPushButton("⋮")
        menu_btn.setFixedSize(self._s(22), self._s(22))
        menu_btn.setFont(QFont("Segoe UI", self._sf(12), QFont.Weight.Bold))
        menu_btn.setStyleSheet(
            "QPushButton{padding:0;color:#888;border:none;background:transparent}"
            "QPushButton:hover{color:#cccccc;background:transparent}"
        )
        menu_btn.setToolTip("Player options")
        menu_btn.setAutoDefault(False)
        menu_btn.setDefault(False)
        menu_btn.clicked.connect(lambda _, lbl=name_lbl, btn=menu_btn: self._show_player_menu(lbl.text(), btn))
        layout.addWidget(menu_btn)

        self._row_frames[name] = frame
        self._score_labels[name] = score_lbl
        return frame

    # ------------------------------------------------------------------
    # Actions
    # ------------------------------------------------------------------

    def _remove_player(self, player_name):
        reply = QMessageBox.question(
            self, "Remove player",
            f"Remove \u2018{player_name}\u2019 from the scoreboard?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
            QMessageBox.StandardButton.No
        )
        if reply != QMessageBox.StandardButton.Yes:
            return
        # Optimistic UI: remove row immediately
        self._optimistic_removed.add(player_name)
        self._optimistic_added.discard(player_name)
        frame = self._row_frames.pop(player_name, None)
        if frame:
            self._list_layout.removeWidget(frame)
            frame.deleteLater()
        self._score_labels.pop(player_name, None)
        self._pending_labels.pop(player_name, None)
        self._optimistic_scores.pop(player_name, None)
        self._pending_deltas.pop(player_name, None)
        timer = self._pending_timers.pop(player_name, None)
        if timer:
            try: timer.stop()
            except RuntimeError: pass
        threading.Thread(
            target=self.sb.remove_player_from_sheet,
            args=(player_name,), daemon=True
        ).start()

    def _archive_session(self):
        host = str(self.sb.config['style'].get('archive_host_name', {}).get('selected', '')).strip()
        reply = QMessageBox.question(
            self,
            "Archive Session",
            "Are you sure you want to archive the session, and clear the data?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
            QMessageBox.StandardButton.No,
        )
        if reply != QMessageBox.StandardButton.Yes:
            return

        progress = QProgressDialog("Archiving session...", None, 0, 0, self)
        progress.setWindowTitle("Archiving")
        progress.setCancelButton(None)
        progress.setWindowModality(Qt.WindowModality.ApplicationModal)
        progress.setMinimumDuration(0)
        progress.setAutoClose(False)
        progress.setAutoReset(False)
        progress.setFixedSize(progress.sizeHint())
        progress.show()

        state = {"done": False, "ok": False, "error": ""}

        def _worker():
            try:
                state["ok"] = bool(self.sb.archive_current_session(host))
            except Exception as ex:
                state["error"] = str(ex)
                state["ok"] = False
            finally:
                state["done"] = True

        threading.Thread(target=_worker, daemon=True).start()

        def _poll_done():
            if not state["done"]:
                QTimer.singleShot(120, _poll_done)
                return

            try:
                progress.close()
            except Exception:
                pass

            if state["ok"]:
                QMessageBox.information(self, "Archive Complete", "Session archived successfully.")
                self._refresh_players()
            else:
                msg = state["error"] or "Archive did not complete. Check console for details."
                QMessageBox.warning(self, "Archive Failed", msg)

        QTimer.singleShot(120, _poll_done)

    def _clear_all_players(self):
        if not self._row_frames and not self._optimistic_added:
            return
        reply = QMessageBox.question(
            self, "Remove all players",
            "Remove ALL players from the scoreboard and clear the score change history?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
            QMessageBox.StandardButton.No
        )
        if reply != QMessageBox.StandardButton.Yes:
            return
        # Snapshot names currently known so they stay hidden until sheet delete completes.
        names_before_clear = list(self._row_frames.keys())
        for n, _ in self._get_current_players():
            if n and n not in names_before_clear:
                names_before_clear.append(n)

        # Optimistic UI: wipe all rows immediately
        for name, frame in list(self._row_frames.items()):
            self._list_layout.removeWidget(frame)
            frame.deleteLater()
        self._row_frames.clear()
        self._score_labels.clear()
        self._pending_labels.clear()
        self._optimistic_scores.clear()
        self._optimistic_added.clear()
        self._optimistic_removed = set(names_before_clear)
        self._pending_deltas.clear()
        for timer in list(self._pending_timers.values()):
            try: timer.stop()
            except RuntimeError: pass
        self._pending_timers.clear()
        # Clear score change history
        try:
            open(os.path.join(SCOREBOARD_DATA_DIR, "score_changes.json"), "w", encoding="utf-8").close()
        except Exception as e:
            print(f"Error clearing score history: {e}")
        threading.Thread(target=self.sb.remove_all_players_from_sheet, daemon=True).start()

    def _apply_delta(self, player_name, delta):
        threading.Thread(
            target=self.sb.write_score_to_sheet,
            args=(player_name, delta),
            daemon=True
        ).start()

    def _queue_delta(self, player_name, delta):
        """Accumulate delta and start/restart the commit timer(s)."""
        delay = int(self.sb.config['style'].get('delta_commit_delay', {}).get('selected', 1500))

        # Instant + auto-send + not together: fire immediately, skip queue
        if delay == 0 and self._auto_send and not self._delay_together:
            score_lbl = self._score_labels.get(player_name)
            if score_lbl:
                try:
                    new_score = _parse_score_label(score_lbl.text()) + delta
                    score_lbl.setText(_pm_format_score(new_score))
                    self._optimistic_scores[player_name] = new_score
                except RuntimeError:
                    pass
            self._apply_delta(player_name, delta)
            return

        # Accumulate
        self._pending_deltas[player_name] = self._pending_deltas.get(player_name, 0.0) + delta
        acc = self._pending_deltas[player_name]

        # Update preview label
        lbl = self._pending_labels.get(player_name)
        if lbl:
            sign = '+' if acc >= 0 else ''
            lbl.setText(f"[{sign}{acc:g}]")
            lbl.setStyleSheet(
                "color: #66dd88; background: transparent;" if acc >= 0
                else "color: #ff7070; background: transparent;"
            )
            lbl.show()

        if not self._auto_send:
            # Manual mode: stop any running timers, wait for SUBMIT
            timer = self._pending_timers.pop(player_name, None)
            if timer:
                try: timer.stop()
                except RuntimeError: pass
            if self._global_timer:
                try: self._global_timer.stop()
                except RuntimeError: pass
            self._clear_submit_deadline(player_name)
            return

        if self._delay_together:
            # Shared timer — any press resets it for ALL players
            for t in list(self._pending_timers.values()):
                try: t.stop()
                except RuntimeError: pass
            self._pending_timers.clear()
            self._timer_deadlines.clear()  # per-player deadlines invalidated by TOGETHER reset
            if delay == 0:
                self._flush_all_pending()
                return
            if self._global_timer is None:
                self._global_timer = QTimer(self)
                self._global_timer.setSingleShot(True)
                self._global_timer.timeout.connect(self._flush_all_pending)
            else:
                self._global_timer.stop()
            self._global_timer.start(delay)
            self._set_global_deadline(delay)
        else:
            # Per-player timer
            if self._global_timer:
                try: self._global_timer.stop()
                except RuntimeError: pass
            timer = self._pending_timers.get(player_name)
            if timer is None:
                timer = QTimer(self)
                timer.setSingleShot(True)
                timer.timeout.connect(lambda n=player_name: self._commit_pending(n))
                self._pending_timers[player_name] = timer
            else:
                timer.stop()
            timer.start(delay)
            self._set_submit_deadline(player_name, delay)

    def _commit_pending(self, player_name):
        """Send the accumulated pending delta for a player to the sheet."""
        delta = self._pending_deltas.pop(player_name, 0.0)
        self._pending_timers.pop(player_name, None)
        self._clear_submit_deadline(player_name)
        lbl = self._pending_labels.get(player_name)
        if lbl:
            lbl.hide()
            lbl.setText("")
        if delta != 0.0:
            score_lbl = self._score_labels.get(player_name)
            if score_lbl:
                try:
                    new_score = _parse_score_label(score_lbl.text()) + delta
                    score_lbl.setText(_pm_format_score(new_score))
                    self._optimistic_scores[player_name] = new_score
                except RuntimeError:
                    pass
            self._apply_delta(player_name, delta)

    def _flush_all_pending(self):
        """Immediately send all accumulated pending deltas and clear state."""
        for name in list(self._pending_deltas.keys()):
            timer = self._pending_timers.pop(name, None)
            if timer:
                try: timer.stop()
                except RuntimeError: pass
            lbl = self._pending_labels.get(name)
            if lbl:
                lbl.hide()
                lbl.setText("")
            delta = self._pending_deltas.pop(name, 0.0)
            if delta != 0.0:
                score_lbl = self._score_labels.get(name)
                if score_lbl:
                    try:
                        new_score = _parse_score_label(score_lbl.text()) + delta
                        score_lbl.setText(_pm_format_score(new_score))
                        self._optimistic_scores[name] = new_score
                    except RuntimeError:
                        pass
                self._apply_delta(name, delta)
        self._clear_submit_deadline()

    def _start_countdown_ticker(self):
        """Start (or keep running) the 100ms ticker that updates the SUBMIT button countdown."""
        if self._countdown_timer is None:
            self._countdown_timer = QTimer(self)
            self._countdown_timer.setInterval(100)
            self._countdown_timer.timeout.connect(self._tick_submit_btn)
        if not self._countdown_timer.isActive():
            self._countdown_timer.start()

    def _tick_submit_btn(self):
        """Update the SUBMIT button text with the nearest pending deadline."""
        try:
            btn = self._submit_btn_ref
            if btn is None:
                return
            now = time.monotonic()
            nearest = None
            if self._global_deadline is not None:
                nearest = self._global_deadline
            for dl in self._timer_deadlines.values():
                if nearest is None or dl < nearest:
                    nearest = dl
            if nearest is None or nearest <= now:
                btn.setText("SUBMIT")
                if self._countdown_timer and self._countdown_timer.isActive():
                    # Stop only when no pending timers remain
                    if not self._pending_timers and self._global_timer is None:
                        self._countdown_timer.stop()
            else:
                rem = nearest - now
                btn.setText(f"SUBMIT {rem:.1f}s")
        except RuntimeError:
            pass  # widget deleted

    def _set_submit_deadline(self, name, delay_ms):
        """Record deadline for per-player timer and start ticker."""
        self._timer_deadlines[name] = time.monotonic() + delay_ms / 1000.0
        self._start_countdown_ticker()

    def _set_global_deadline(self, delay_ms):
        """Record deadline for global (TOGETHER) timer and start ticker."""
        self._global_deadline = time.monotonic() + delay_ms / 1000.0
        self._start_countdown_ticker()

    def _clear_submit_deadline(self, name=None):
        """Clear deadline(s) after timer fires or is cancelled."""
        if name is not None:
            self._timer_deadlines.pop(name, None)
        else:
            self._timer_deadlines.clear()
            self._global_deadline = None
        self._tick_submit_btn()

    def _set_together(self, checked):
        """Toggle delay-together mode."""
        self._delay_together = checked
        self.sb.config['style']['delta_delay_together']['selected'] = checked
        self.sb.save_config()
        if not checked:
            # Switch to per-player: stop global timer; restart per-player timers for pending
            if self._global_timer:
                try: self._global_timer.stop()
                except RuntimeError: pass
            if self._auto_send:
                delay = int(self.sb.config['style'].get('delta_commit_delay', {}).get('selected', 1500))
                for name in list(self._pending_deltas.keys()):
                    timer = QTimer(self)
                    timer.setSingleShot(True)
                    timer.timeout.connect(lambda n=name: self._commit_pending(n))
                    self._pending_timers[name] = timer
                    timer.start(delay)

    def _set_auto_send(self, checked):
        """Toggle auto-send mode."""
        self._auto_send = checked
        self.sb.config['style']['delta_auto_send']['selected'] = checked
        self.sb.save_config()
        if not checked:
            # Stop all timers, keep pending
            if self._global_timer:
                try: self._global_timer.stop()
                except RuntimeError: pass
            for t in list(self._pending_timers.values()):
                try: t.stop()
                except RuntimeError: pass
            self._pending_timers.clear()
        else:
            # Auto-send re-enabled: flush or restart timers for all pending
            if not self._pending_deltas:
                return
            delay = int(self.sb.config['style'].get('delta_commit_delay', {}).get('selected', 1500))
            if delay == 0:
                self._flush_all_pending()
            elif self._delay_together:
                if self._global_timer is None:
                    self._global_timer = QTimer(self)
                    self._global_timer.setSingleShot(True)
                    self._global_timer.timeout.connect(self._flush_all_pending)
                self._global_timer.start(delay)
            else:
                for name in list(self._pending_deltas.keys()):
                    timer = QTimer(self)
                    timer.setSingleShot(True)
                    timer.timeout.connect(lambda n=name: self._commit_pending(n))
                    self._pending_timers[name] = timer
                    timer.start(delay)

    def _add_player(self):
        name = self._new_name.text().strip()
        if not name:
            self._flash_invalid(self._new_name)
            return
        if name in self._row_frames:
            return
        self._new_name.clear()
        # Optimistic UI: insert row immediately
        self._optimistic_added.add(name)
        row_w = self._build_row(name, 0)
        self._list_layout.insertWidget(self._list_layout.count() - 1, row_w)
        # write_score_to_sheet auto-creates the row; pass delta=0 to start at 0
        self._apply_delta(name, 0)

    def _open_history(self):
        dlg = ScoreHistoryDialog(self)
        dlg.show()

    def _open_past_sessions(self):
        dlg = PastSessionsDialog(self.sb, self)
        dlg.show()

    def _show_player_menu(self, player_name, btn):
        menu = QMenu(self)
        menu.setStyleSheet(
            "QMenu{background:#2a2a2a;color:#ddd;border:1px solid #555;}"
            "QMenu::item{padding:6px 20px;}"
            "QMenu::item:selected{background:#3a3a3a;}"
        )
        act_colors  = menu.addAction("Set colors\u2026")
        act_team    = menu.addAction("Set team\u2026")
        act_no_team = menu.addAction("Remove team")
        menu.addSeparator()
        act_remove  = menu.addAction("Remove player")
        chosen = menu.exec(btn.mapToGlobal(btn.rect().bottomLeft()))
        if chosen == act_colors:
            dlg = PlayerColorDialog(player_name, self.sb.player_colors.get(player_name, {}), self)
            if dlg.exec():
                bg_hex, text_hex = dlg.colors()
                self.sb.player_colors[player_name] = {"bg": bg_hex, "text": text_hex}
                threading.Thread(
                    target=self.sb.write_player_color_to_sheet,
                    args=(player_name, bg_hex, text_hex), daemon=True
                ).start()
        elif chosen == act_team:
            self._set_player_team(player_name)
        elif chosen == act_no_team:
            threading.Thread(
                target=self.sb.set_team_on_sheet,
                args=(player_name, ""), daemon=True
            ).start()
        elif chosen == act_remove:
            self._remove_player(player_name)

    def _set_player_team(self, player_name):
        """Open a dialog with autocomplete to set a team for this player."""
        player_teams = self._get_player_teams()
        self._update_team_names(player_teams)

        dlg = QDialog(self)
        dlg.setWindowTitle(f"Set Team \u2014 {player_name}")
        dlg.setModal(True)
        dlg.setStyleSheet(self._DARK_STYLE)
        lyt = QVBoxLayout(dlg)
        lyt.addWidget(QLabel(f"Team for <b>{player_name}</b>:"))
        team_edit = QLineEdit(player_teams.get(player_name, ""))
        team_edit.setPlaceholderText("Team name")
        team_edit.setFixedHeight(self._s(self._base_add_h))
        completer = QCompleter(self._team_names_model, team_edit)
        completer.setCaseSensitivity(Qt.CaseSensitivity.CaseInsensitive)
        completer.setFilterMode(Qt.MatchFlag.MatchContains)
        completer.setCompletionMode(QCompleter.CompletionMode.PopupCompletion)
        team_edit.setCompleter(completer)
        team_row = QHBoxLayout()
        team_row.addWidget(team_edit, 1)
        team_row.addWidget(self._autocomplete_dropdown(team_edit, "Show all teams"))
        lyt.addLayout(team_row)
        btn_row = QHBoxLayout()
        ok_btn     = QPushButton("Set")
        cancel_btn = QPushButton("Cancel")
        btn_row.addWidget(ok_btn)
        btn_row.addWidget(cancel_btn)
        lyt.addLayout(btn_row)

        ok_btn.clicked.connect(dlg.accept)
        cancel_btn.clicked.connect(dlg.reject)
        team_edit.returnPressed.connect(dlg.accept)
        team_edit.setFocus()
        team_edit.selectAll()
        dlg.resize(300, 120)

        if dlg.exec():
            team = team_edit.text().strip()
            threading.Thread(
                target=self.sb.set_team_on_sheet,
                args=(player_name, team), daemon=True
            ).start()
        dlg.deleteLater()

    def _fetch_team_names(self):
        """Fetch team names from the Teams sheet for autocomplete."""
        try:
            ts = self.sb.teams_sheet
            if not ts:
                return
            rows = ts.get_all_values()
            if not rows:
                return
            # Teams sheet: first column of every non-header row is a team name
            header = [h.strip().upper() for h in rows[0]]
            col = header.index("TEAM") if "TEAM" in header else 0
            names = [row[col].strip() for row in rows[1:] if len(row) > col and row[col].strip()]
            # Keep the fallback for a headerless list with a single team name.
            if not names and "TEAM" not in header:
                names = [row[0].strip() for row in rows if row and row[0].strip()]
            print(f"Team autocomplete: loaded {len(names)} teams.")
            self._teams_fetched.emit(ts, names)
        except Exception as e:
            print(f"Error fetching team names: {e}")

    def _on_teams_fetched(self, sheet, names):
        if sheet is self.sb.teams_sheet:
            self._cached_team_names = names
            self.sb._pm_cached_team_names = list(names)
            self._update_team_names(self._get_player_teams())

    def reload_autocomplete(self):
        """Clear suggestions on sheet change and reload the saved team list."""
        self._cached_team_names = []
        self.sb._pm_cached_team_names = []
        self._name_completer_model.setStringList([])
        self._team_names_model.setStringList([])
        threading.Thread(target=self._fetch_team_names, daemon=True).start()

    @staticmethod
    def _flash_invalid(edit: QLineEdit):
        """Briefly tint the field red to indicate bad input."""
        edit.setProperty("invalid", "true")
        edit.setStyle(edit.style())
        QTimer.singleShot(1200, lambda: (
            edit.setProperty("invalid", "false"),
            edit.setStyle(edit.style())
        ))

    def refresh_delta_buttons(self):
        """Rebuild entire UI at updated scale (also called on delta config change)."""
        self._scale = self.sb.config['style'].get('control_panel_scale', {}).get('selected', 100) / 100.0
        self._base_btn_w   = int(self.sb.config['style'].get('delta_button_width', {}).get('selected', 32))
        self._base_score_w = int(self.sb.config['style'].get('score_column_width', {}).get('selected', 52))
        self._base_name_w  = int(self.sb.config['style'].get('name_column_width', {}).get('selected', 80))
        self._delay_together = bool(self.sb.config['style'].get('delta_delay_together', {}).get('selected', False))
        self._auto_send      = bool(self.sb.config['style'].get('delta_auto_send', {}).get('selected', True))
        # Cancel any queued deltas before rebuilding
        if self._global_timer:
            try: self._global_timer.stop()
            except RuntimeError: pass
        self._global_timer = None
        for t in self._pending_timers.values():
            try: t.stop()
            except RuntimeError: pass
        self._pending_deltas.clear()
        self._pending_timers.clear()
        self._pending_labels.clear()
        self._row_frames.clear()
        self._score_labels.clear()
        self._init_ui()
        self._refresh_players()

    # ------------------------------------------------------------------
    # Lifecycle
    # ------------------------------------------------------------------

    def closeEvent(self, event):
        self._refresh_timer.stop()
        # Save position so it can be restored next time
        try:
            pos = self.pos()
            self.sb.config['control_panel_position'] = {"x": pos.x(), "y": pos.y()}
        except Exception:
            pass
        # Save position change without touching control_panel_open —
        # that setting is purely an "open on startup" preference, not live state
        try:
            if not self.sb._app_closing:
                self.sb.save_config()
        except Exception:
            pass
        event.accept()


# ========== AREA SELECTOR WIDGET ==========
class AreaSelectorWidget(QWidget):
    """Full-screen transparent widget for selecting popup area by drawing a rectangle"""
    def __init__(self, config_dialog, margin_widget, screen_geom=None):
        super().__init__(None, Qt.WindowType.FramelessWindowHint | Qt.WindowType.WindowStaysOnTopHint)
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)
        self.setAttribute(Qt.WidgetAttribute.WA_DeleteOnClose)
        self.config_dialog = config_dialog
        self.margin_widget = margin_widget
        # Screen this selector covers; percentages are computed relative to it so the
        # drawn area maps to the same screen the scoreboard (and its popups) is on.
        self.screen_geom = screen_geom if screen_geom is not None else QApplication.primaryScreen().geometry()
        
        self.start_pos = None
        self.end_pos = None
        self.drawing = False
        
        self.setCursor(Qt.CursorShape.CrossCursor)
    
    def mousePressEvent(self, event):
        if event.button() == Qt.MouseButton.LeftButton:
            self.start_pos = event.position().toPoint()
            self.drawing = True
            self.update()
        elif event.button() == Qt.MouseButton.RightButton:
            # Cancel and close on right-click
            self.hide()
            QTimer.singleShot(200, self.deleteLater)
    
    def mouseMoveEvent(self, event):
        if self.drawing:
            self.end_pos = event.position().toPoint()
            self.update()
    
    def mouseReleaseEvent(self, event):
        if event.button() == Qt.MouseButton.LeftButton and self.drawing:
            self.end_pos = event.position().toPoint()
            self.drawing = False
            
            try:
                # Hide immediately to stop painting
                self.hide()

                # Calculate percentages relative to the screen this selector covers
                screen = self.screen_geom
                screen_width = screen.width()
                screen_height = screen.height()
                
                # Get rectangle bounds
                x1 = min(self.start_pos.x(), self.end_pos.x())
                x2 = max(self.start_pos.x(), self.end_pos.x())
                y1 = min(self.start_pos.y(), self.end_pos.y())
                y2 = max(self.start_pos.y(), self.end_pos.y())
                
                # Convert to percentages
                x1_percent = int((x1 / screen_width) * 100)
                x2_percent = int((x2 / screen_width) * 100)
                y1_percent = int((y1 / screen_height) * 100)
                y2_percent = int((y2 / screen_height) * 100)
                
                # Update the input field
                if self.margin_widget:
                    self.margin_widget.setText(f"[[{x1_percent},{x2_percent}],[{y1_percent},{y2_percent}]]")
                
                # Close with delay
                QTimer.singleShot(200, self.deleteLater)
            except Exception as e:
                print(f"Error in mouseReleaseEvent: {e}")
                traceback.print_exc()
                self.deleteLater()
    
    def keyPressEvent(self, event):
        if event.key() == Qt.Key.Key_Escape:
            self.close()
    
    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        
        # Always draw semi-transparent overlay
        painter.fillRect(self.rect(), QColor(0, 0, 0, 100))
        
        # Draw instructions at top
        instructions_text = "Click and drag to select the popup area. Right-click or ESC to cancel."
        painter.setPen(QPen(QColor(255, 255, 255), 1))
        painter.setFont(QFont("Arial", 16, QFont.Weight.Bold))
        text_rect = painter.fontMetrics().boundingRect(instructions_text)
        text_x = (self.width() - text_rect.width()) // 2
        text_y = 40
        painter.fillRect(text_x - 20, text_y - 25, text_rect.width() + 40, 40, QColor(0, 0, 0, 200))
        painter.drawText(text_x, text_y, instructions_text)
        
        # If we have a selection, draw it
        if self.start_pos and self.end_pos:
            # Get rectangle bounds
            x1 = min(self.start_pos.x(), self.end_pos.x())
            x2 = max(self.start_pos.x(), self.end_pos.x())
            y1 = min(self.start_pos.y(), self.end_pos.y())
            y2 = max(self.start_pos.y(), self.end_pos.y())
            
            # Clear the selected rectangle (make it more transparent)
            painter.setCompositionMode(QPainter.CompositionMode.CompositionMode_Clear)
            painter.fillRect(x1, y1, x2 - x1, y2 - y1, QColor(0, 0, 0, 0))
            
            # Draw border around selection
            painter.setCompositionMode(QPainter.CompositionMode.CompositionMode_SourceOver)
            painter.setPen(QPen(QColor(0, 255, 0), 3))
            painter.drawRect(x1, y1, x2 - x1, y2 - y1)
            
            # Draw dimension text
            screen = self.screen_geom
            x1_percent = int((x1 / screen.width()) * 100)
            x2_percent = int((x2 / screen.width()) * 100)
            y1_percent = int((y1 / screen.height()) * 100)
            y2_percent = int((y2 / screen.height()) * 100)
            
            dim_text = f"X: {x1_percent}% - {x2_percent}%  |  Y: {y1_percent}% - {y2_percent}%"
            painter.setPen(QPen(QColor(255, 255, 255), 1))
            painter.setFont(QFont("Arial", 14, QFont.Weight.Bold))
            
            # Draw text background
            dim_rect = painter.fontMetrics().boundingRect(dim_text)
            dim_x = (self.width() - dim_rect.width()) // 2
            dim_y = y2 + 30
            # Make sure text doesn't go off screen
            if dim_y + 30 > self.height():
                dim_y = y1 - 30
            painter.fillRect(dim_x - 10, dim_y - 20, dim_rect.width() + 20, 30, QColor(0, 0, 0, 200))
            painter.drawText(dim_x, dim_y, dim_text)


# ========== SCORE POPUP WIDGET ==========
class OutlinedTextWidget(QWidget):
    """Widget that draws text with an outline using QPainter"""
    def __init__(self, text, font, text_color, outline_color, outline_width=3):
        super().__init__()
        self.text = text
        self.font = font
        self.text_color = QColor(text_color)
        self.outline_color = QColor(outline_color)
        self.outline_width = outline_width
        
        # Set transparent background
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)
        
        # Calculate size needed for text
        fm = QFontMetrics(font)
        lines = text.split('\n')
        self.text_width = max(fm.horizontalAdvance(line) for line in lines)
        self.text_height = fm.height() * len(lines)
        
        # Add padding
        padding = scl(60)  # 30px on each side
        self.setMinimumSize(self.text_width + padding, self.text_height + padding)
    
    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        painter.setFont(self.font)
        
        # Get text bounds
        rect = self.rect()
        lines = self.text.split('\n')
        fm = QFontMetrics(self.font)
        line_height = fm.height()
        total_height = line_height * len(lines)
        
        # Calculate starting Y position to center vertically
        y_offset = (rect.height() - total_height) // 2 + fm.ascent()
        
        # Draw outline by drawing text multiple times with slight offsets
        for line_idx, line in enumerate(lines):
            y_pos = y_offset + line_idx * line_height
            
            # Create a rect for this line at the correct Y position
            line_rect = rect.adjusted(0, y_pos - y_offset, 0, y_pos - y_offset)
            
            # Draw outline in 8 directions
            painter.setPen(QPen(self.outline_color, self.outline_width))
            for dx in [-self.outline_width, 0, self.outline_width]:
                for dy in [-self.outline_width, 0, self.outline_width]:
                    if dx != 0 or dy != 0:  # Skip center
                        painter.drawText(line_rect.adjusted(dx, dy, dx, dy), 
                                       Qt.AlignmentFlag.AlignHCenter, line)
            
            # Draw main text
            painter.setPen(QPen(self.text_color, 0))
            painter.drawText(line_rect, Qt.AlignmentFlag.AlignHCenter, line)


class ScorePopup(QWidget):
    """Animated score change popup"""
    # Shared timer drives all active popups together to avoid N concurrent QTimers
    _shared_timer = None
    _registry = []  # list of active ScorePopup instances

    @classmethod
    def _ensure_shared_timer(cls):
        if cls._shared_timer is None:
            cls._shared_timer = QTimer()
            cls._shared_timer.setInterval(15)
            cls._shared_timer.timeout.connect(cls._tick_all)
        if not cls._shared_timer.isActive():
            cls._shared_timer.start()

    @classmethod
    def _tick_all(cls):
        for popup in list(cls._registry):
            popup.animate()

    def showEvent(self, event):
        super().showEvent(event)
        # Remove Windows 11 DWM shadow/border around transparent windows.
        # Must be done after show() so DWM has applied its extended styles.
        if sys.platform == "win32":
            try:
                hwnd = int(self.winId())
                # Disable non-client rendering (removes drop shadow box)
                DWMWA_NCRENDERING_POLICY = 2
                DWMNCRP_DISABLED = ctypes.c_int(1)
                ctypes.windll.dwmapi.DwmSetWindowAttribute(
                    hwnd, DWMWA_NCRENDERING_POLICY,
                    ctypes.byref(DWMNCRP_DISABLED), ctypes.sizeof(DWMNCRP_DISABLED)
                )
                # Also suppress the 1px accent border highlight
                DWMWA_BORDER_COLOR = 34
                DWMWA_COLOR_NONE = ctypes.c_uint(0xFFFFFFFE)
                ctypes.windll.dwmapi.DwmSetWindowAttribute(
                    hwnd, DWMWA_BORDER_COLOR,
                    ctypes.byref(DWMWA_COLOR_NONE), ctypes.sizeof(DWMWA_COLOR_NONE)
                )
            except Exception:
                pass

    def _register(self):
        ScorePopup._registry.append(self)
        ScorePopup._ensure_shared_timer()

    def _unregister(self):
        try:
            ScorePopup._registry.remove(self)
        except ValueError:
            pass

    def __init__(self, player_name, delta, parent_window=None, text_only=False):
        super().__init__(None, Qt.WindowType.FramelessWindowHint | Qt.WindowType.WindowStaysOnTopHint | Qt.WindowType.Tool | Qt.WindowType.NoDropShadowWindowHint)
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)
        self.setAttribute(Qt.WidgetAttribute.WA_DeleteOnClose)

        self.parent_window = parent_window
        self.text_only = text_only
        
        # Setup UI
        layout = QVBoxLayout()
        layout.setContentsMargins(0, 0, 0, 0)
        
        # Get player color (consistent based on name hash)
        bg_color, text_color = self.get_player_color(player_name, delta)
        
        # Format the delta
        delta_str = str(delta)
        if not delta_str.startswith("-"):
            delta_str = f"+{delta_str}"
        
        # Create label with player name and delta
        try:
            delta_str_clean = str(delta).replace("+", "").replace("¼", ".25").replace("½", ".5").replace("¾", ".75")
            delta_num = float(delta_str_clean)
        except:
            delta_num = 0
        
        # Get configurable PT text
        pt_text = parent_window.config['style'].get('score_popup_pt_text', {}).get('selected', 'PT') if parent_window else 'PT'
        pt_text = pt_text.strip() if pt_text else ''
        
        # Build the text - if pt_text is blank, don't show any point label
        if pt_text:
            # Add 's' for plural if text doesn't already end with 's' and points != 1
            if abs(delta_num) == 1:
                point_str = pt_text
            else:
                # Add 's' only if the text doesn't already end with 's' or 'S'
                if not pt_text.endswith('s') and not pt_text.endswith('S'):
                    point_str = f"{pt_text}s"
                else:
                    point_str = pt_text
            text = f"{player_name}\n{delta_str} {point_str}"
        else:
            # No PT text configured - just show name and delta
            text = f"{player_name}\n{delta_str}"
        
        # Get size multiplier from config
        size_percent = parent_window.config['style']['score_popup_size']['selected'] if parent_window else 100
        size_mult = size_percent / 100.0
        
        #use the score font from settings
        score_font = parent_window.config['style']['score_font']['selected'] if parent_window else "Consolas"
        font = QFont(score_font, int(scl(50) * size_mult), QFont.Weight.Bold)

        if text_only:
            # Use outlined text widget with bg_color as outline
            label = OutlinedTextWidget(text, font, text_color, bg_color, outline_width=int(scl(4) * size_mult))
        else:
            # Use regular label with background
            label = OutlinedLabel(text)
            label.setFont(font)
            # Apply outline if enabled in config
            text_outline = self.parent_window.config['style'].get('text_outline', {}).get('selected', False)
            if text_outline:
                label.set_outline(True)
            label.setStyleSheet(f"""
                color: {text_color};
                background-color: {bg_color};
                padding: {int(scl(20) * size_mult)}px {int(scl(30) * size_mult)}px;
            """)
            label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        
        layout.addWidget(label)
        self.setLayout(layout)
        
        # Get popup dimensions
        self.adjustSize()
        popup_width = self.width()
        popup_height = self.height()
        # Position relative to the screen the scoreboard is on, so popups follow it
        # onto secondary monitors instead of always appearing on the main screen.
        if parent_window is not None:
            screen = parent_window.current_screen_geometry()
        else:
            screen = QApplication.primaryScreen().geometry()
        screen_width = screen.width()
        screen_height = screen.height()
        screen_x = screen.x()
        screen_y = screen.y()

        # Movement parameters - move up for positive delta, down for negative
        # Movement distance can be configured (base pixels before size multiplier)
        # Interpret distance as percentage of screen height (for backward-compatibility,
        # accept legacy pixel values > 100)
        raw_distance = parent_window.config['style'].get('score_popup_move', {}).get('selected', 10) if parent_window else 10
        try:
            raw_distance_num = float(raw_distance)
        except Exception:
            raw_distance_num = 10.0
        if raw_distance_num > 100:
            # legacy pixels -> use as pixels scaled
            distance_pixels = int(scl(int(raw_distance_num)) * size_mult)
        else:
            # treat as percentage of screen height
            pct = max(0.0, min(100.0, raw_distance_num))
            distance_pixels = int((pct / 100.0) * screen_height)

        # Get the popup area height from margins config
        if parent_window and hasattr(parent_window, "config") and "style" in parent_window.config and "score_popup_margins" in parent_window.config["style"]:
            margins = parent_window.config["style"]["score_popup_margins"]["selected"]
            popup_area_height = int(screen_height * ((margins[1][1] - margins[1][0]) / 100))
        else:
            popup_area_height = int(screen_height * 0.7)  # Default to 70% of screen

        # Only reduce movement if movement + popup height would exceed the popup area height.
        # In that case, reduce to the minimal amount needed so movement + popup_height <= popup_area_height.
        if distance_pixels + popup_height > popup_area_height:
            distance_pixels = max(0, int(popup_area_height - popup_height))
        self.total_movement = distance_pixels

        # Find non-overlapping position, accounting for movement range
        x, y = self.find_non_overlapping_position(popup_width, popup_height, screen_width, screen_height, self.total_movement, delta_num > 0, screen_x, screen_y)

        if delta_num > 0:
            # Positive: move up, so start lower
            self.start_y = y + self.total_movement
            self.movement_direction = -1
        else:
            # Negative: move down, so start higher
            self.start_y = y - self.total_movement
            self.movement_direction = 1

        self.x = x
        self.current_y = self.start_y
        self.move(x, int(self.start_y))

        # Initialize with full transparency
        self.setWindowOpacity(0)

        # Track this popup's position
        if self.parent_window:
            self.parent_window.active_popups.append((x, self.start_y, popup_width, popup_height, self))

        # Animation parameters (durations in milliseconds)
        self.fade_in_duration = 250  # 0.25 second fade in (fixed)
        # Display duration configurable
        display_val = parent_window.config['style'].get('score_popup_time', {}).get('selected', 500) if parent_window else 500
        try:
            display_val = int(display_val)
        except Exception:
            display_val = 500
        self.display_duration = display_val
        self.fade_out_duration = 250  # 0.25 second fade out (fixed)
        self.total_duration = self.fade_in_duration + self.display_duration + self.fade_out_duration
        self.max_alpha = 0.95

        # Time-based animation — record start time and register with the shared timer
        self._anim_start_ms = time.monotonic() * 1000
        self._anim_monotonic = time.monotonic  # cache reference to avoid repeated attribute lookup
        self._last_int_y = int(self.start_y)
        self._last_alpha = -1.0  # force first paint
        self._register()
    
    def get_player_color(self, player_name, delta):
        """Generate a consistent color for a player based on their name, or use custom colors if available"""
        # Generate consistent color based on name
        bg_rgb = generate_player_color(player_name)
        default_bg = f"#{bg_rgb[0]:02x}{bg_rgb[1]:02x}{bg_rgb[2]:02x}"

        # Generate contrasting text color (always contrasting now, even in text-only mode)
        text_rgb = get_contrasting_text_color(bg_rgb, player_name, contrasting=True)
        default_text = f"#{text_rgb[0]:02x}{text_rgb[1]:02x}{text_rgb[2]:02x}"

        # Check if player has custom colors defined
        if self.parent_window and player_name in self.parent_window.player_colors:
            colors = self.parent_window.player_colors[player_name]
            bg = colors.get("bg", "").strip()
            text = colors.get("text", "").strip()
            # Use custom colors if valid
            final_bg = bg if bg else default_bg
            final_text = text if text else default_text
            return final_bg, final_text

        return default_bg, default_text
    
    def find_non_overlapping_position(self, popup_width, popup_height, screen_width, screen_height, total_movement, moves_up, screen_x=0, screen_y=0):
        """Find a position in center area of screen that keeps the entire popup path within margins.

        screen_x/screen_y are the target screen's top-left offset in global coordinates,
        so the returned position lands on the scoreboard's screen rather than the primary one.
        """
        # Get margins from config if available, otherwise use center 70% of screen
        if self.parent_window and hasattr(self.parent_window, "config") and "style" in self.parent_window.config and "score_popup_margins" in self.parent_window.config["style"]:
            margins = self.parent_window.config["style"]["score_popup_margins"]["selected"]
            center_x_start = screen_x + int(screen_width * (margins[0][0] / 100))
            center_x_end = screen_x + int(screen_width * (margins[0][1] / 100)) - popup_width
            center_y_start = screen_y + int(screen_height * (margins[1][0] / 100))
            center_y_end = screen_y + int(screen_height * (margins[1][1] / 100)) - popup_height
        else:
            center_x_start = screen_x + int(screen_width * 0.15)
            center_x_end = screen_x + int(screen_width * 0.85) - popup_width
            center_y_start = screen_y + int(screen_height * 0.15)
            center_y_end = screen_y + int(screen_height * 0.85) - popup_height
        
        # Account for movement: the popup will move total_movement pixels
        # If moving up (positive delta), start position is y + total_movement, ends at y
        # If moving down (negative delta), start position is y - total_movement, ends at y
        # So we need to constrain y such that the entire path stays within margins
        if moves_up:
            # Moving up: starts at y + total_movement (bottom), ends at y (top)
            # Need: y >= center_y_start and y + total_movement + popup_height <= center_y_end + popup_height
            # Simplifies to: y + total_movement <= center_y_end
            center_y_end = max(center_y_start, center_y_end - total_movement)
        else:
            # Moving down: starts at y - total_movement (top), ends at y (bottom)
            # Need: y - total_movement >= center_y_start and y <= center_y_end
            center_y_start = min(center_y_end, center_y_start + total_movement)
        
        # Ensure valid ranges
        if center_x_end < center_x_start:
            center_x_end = center_x_start
        if center_y_end < center_y_start:
            center_y_end = center_y_start
        
        # Get active popups list
        active_popups = self.parent_window.active_popups if self.parent_window else []
        
        # Generate 200 random positions and calculate their minimum distance to existing popups
        candidates = []
        for attempt in range(200):
            x = random.randint(center_x_start, center_x_end)
            y = random.randint(center_y_start, center_y_end)
            
            # Calculate minimum distance to any existing popup
            if len(active_popups) == 0:
                min_distance = float('inf')
            else:
                min_distance = float('inf')
                for px, py, pw, ph, _ in active_popups:
                    # Calculate center points
                    cx1 = x + popup_width / 2
                    cy1 = y + popup_height / 2
                    cx2 = px + pw / 2
                    cy2 = py + ph / 2
                    
                    # Euclidean distance between centers
                    distance = ((cx1 - cx2) ** 2 + (cy1 - cy2) ** 2) ** 0.5
                    min_distance = min(min_distance, distance)
            
            candidates.append((x, y, min_distance))
        
        # Sort by distance (farthest first) and pick the best one
        candidates.sort(key=lambda c: c[2], reverse=True)
        
        # Return the position with maximum minimum distance
        return candidates[0][0], candidates[0][1]
    
    def animate(self):
        """Animate the popup with fade and movement (time-based)"""
        elapsed_time = self._anim_monotonic() * 1000 - self._anim_start_ms

        if elapsed_time >= self.total_duration:
            self.setWindowOpacity(0)
            self._unregister()
            self.close_popup()
            return

        # Calculate alpha based on phase
        if elapsed_time < self.fade_in_duration:
            alpha = (elapsed_time / self.fade_in_duration) * self.max_alpha
        elif elapsed_time < self.fade_in_duration + self.display_duration:
            alpha = self.max_alpha
        else:
            fade_out_elapsed = elapsed_time - self.fade_in_duration - self.display_duration
            alpha = self.max_alpha * (1.0 - fade_out_elapsed / self.fade_out_duration)

        # Calculate movement
        movement_progress = elapsed_time / self.total_duration
        new_y = int(self.start_y + self.movement_direction * self.total_movement * movement_progress)

        # Only call move() when the pixel position actually changes — each move() triggers
        # a DWM compositor redraw on Windows which is the main cost for a single popup
        if new_y != self._last_int_y:
            self._last_int_y = new_y
            self.current_y = new_y
            self.move(self.x, new_y)
            # Update position in parent's active_popups list
            if self.parent_window:
                for i, popup_info in enumerate(self.parent_window.active_popups):
                    if popup_info[4] is self:
                        self.parent_window.active_popups[i] = (self.x, new_y, self.width(), self.height(), self)
                        break

        # Only call setWindowOpacity() when alpha changes meaningfully
        alpha = max(0.0, min(1.0, alpha))
        if abs(alpha - self._last_alpha) >= 0.005:
            self._last_alpha = alpha
            self.setWindowOpacity(alpha)

    def mousePressEvent(self, event):
        """Close/destroy the popup when clicked."""
        try:
            if event.button() == Qt.MouseButton.LeftButton:
                try:
                    self._unregister()
                except Exception:
                    pass
                self.close_popup()
                event.accept()
                return
        except Exception:
            pass
        return super().mousePressEvent(event)
    
    def close_popup(self):
        """Close popup and remove from tracking"""
        if self.parent_window:
            self.parent_window.active_popups = [p for p in self.parent_window.active_popups if p[4] != self]
        self.close()


# ========== COMMAND LISTENER ==========
def listen_for_commands(window):
    """Listen for socket commands"""
    s = socket.socket()
    s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    s.bind(("localhost", COMMAND_PORT))
    s.listen(1)
    while True:
        try:
            conn, _ = s.accept()
            data = conn.recv(1024).decode()
            
            # Use signals for thread-safe execution on main thread
            if data == "hide":
                window.command_signal.execute.emit("hide", None)
            elif data == "show":
                window.command_signal.execute.emit("show", None)
            elif data == "toggle":
                window.command_signal.execute.emit("toggle", None)
            elif data == "to_back":
                window.command_signal.execute.emit("to_back", None)
            elif data == "align":
                window.command_signal.execute.emit("align", None)
            elif data == "extend":
                window.command_signal.execute.emit("extend", None)
            elif data == "shrink":
                window.command_signal.execute.emit("shrink", None)
            elif data == "grow":
                window.command_signal.execute.emit("grow", None)
            elif data == "end":
                window.command_signal.execute.emit("end", None)
            elif data == "align left":
                window.command_signal.execute.emit("align_left", None)
            elif data == "align right":
                window.command_signal.execute.emit("align_right", None)
            elif "[RULES]" in data:
                rules = data.replace("[RULES]", "")
                window.command_signal.execute.emit("set_rules", rules)
            elif "[COLORS]" in data:
                # Extract colors from format [COLORS][BACK]background_color[TEXT]text_color
                color_data = data.replace("[COLORS]", "").strip().split("[TEXT]")
                if len(color_data) == 2:
                    bg_color = color_data[0].replace("[BACK]", "").strip()
                    text_color = color_data[1].strip()
                    window.command_signal.execute.emit("set_colors", (bg_color, text_color))
            elif "[TITLE]" in data:
                title = data.replace("[TITLE]", "").strip()
                window.command_signal.execute.emit("set_title", title)
            elif "[SCORE_WRITE]" in data:
                # Format: [SCORE_WRITE][PLAYER]{name}[DELTA]{delta}
                try:
                    body = data.replace("[SCORE_WRITE]", "")
                    player_part, delta_part = body.split("[DELTA]")
                    player_name = player_part.replace("[PLAYER]", "").strip()
                    delta = float(delta_part.strip())
                    window.command_signal.execute.emit("write_score", (player_name, delta))
                except Exception as parse_err:
                    print(f"SCORE_WRITE parse error: {parse_err}")
            elif "[SCORE_SET]" in data:
                # Format: [SCORE_SET][PLAYER]{name}[SCORE]{value}
                try:
                    body = data.replace("[SCORE_SET]", "")
                    player_part, score_part = body.split("[SCORE]")
                    player_name = player_part.replace("[PLAYER]", "").strip()
                    score = float(score_part.strip())
                    window.command_signal.execute.emit("set_score", (player_name, score))
                except Exception as parse_err:
                    print(f"SCORE_SET parse error: {parse_err}")
            elif "[PLAYER_ADD]" in data:
                # Format: [PLAYER_ADD][NAME]{name}
                try:
                    player_name = data.replace("[PLAYER_ADD]", "").replace("[NAME]", "").strip()
                    window.command_signal.execute.emit("write_score", (player_name, 0))
                except Exception as parse_err:
                    print(f"PLAYER_ADD parse error: {parse_err}")
            elif "[PLAYER_REMOVE]" in data:
                # Format: [PLAYER_REMOVE][NAME]{name}
                try:
                    player_name = data.replace("[PLAYER_REMOVE]", "").replace("[NAME]", "").strip()
                    window.command_signal.execute.emit("remove_player", player_name)
                except Exception as parse_err:
                    print(f"PLAYER_REMOVE parse error: {parse_err}")
            elif "[PLAYER_SET_TEAM]" in data:
                # Format: [PLAYER_SET_TEAM][NAME]{name}[TEAM]{team}
                try:
                    body = data.replace("[PLAYER_SET_TEAM]", "")
                    name_part, team_part = body.split("[TEAM]")
                    player_name = name_part.replace("[NAME]", "").strip()
                    team_name   = team_part.strip()
                    window.command_signal.execute.emit("set_team", (player_name, team_name))
                except Exception as parse_err:
                    print(f"PLAYER_SET_TEAM parse error: {parse_err}")
            elif data == "[GET_TEAM_NAMES]":
                window.command_signal.execute.emit("get_team_names", None)
            elif data == "[REFRESH_PLAYER_NAMES]":
                window.command_signal.execute.emit("refresh_player_names", None)
            elif "[PLAYER_RENAME]" in data:
                # Format: [PLAYER_RENAME][OLD]{old}[NEW]{new}
                try:
                    body = data.replace("[PLAYER_RENAME]", "")
                    old_part, new_part = body.split("[NEW]")
                    old_name = old_part.replace("[OLD]", "").strip()
                    new_name = new_part.strip()
                    window.command_signal.execute.emit("rename_player", (old_name, new_name))
                except Exception as parse_err:
                    print(f"PLAYER_RENAME parse error: {parse_err}")
            elif data == "[CLEAR_ALL]":
                window.command_signal.execute.emit("clear_all", None)
            elif data.startswith("[ARCHIVE]"):
                # Format: [ARCHIVE] or [ARCHIVE][HOST]{host}
                host_name = ""
                try:
                    body = data[len("[ARCHIVE]"):].strip()
                    if body.startswith("[HOST]"):
                        host_name = body.replace("[HOST]", "", 1).strip()
                except Exception as parse_err:
                    print(f"ARCHIVE parse error: {parse_err}")
                window.command_signal.execute.emit("archive", host_name)
            elif "[SUBMITTED]" in data:
                player_name = data.replace("[SUBMITTED]", "").strip()
                if player_name:
                    window.command_signal.execute.emit("set_submitted", player_name)
            elif "[SERVED]" in data:
                player_name = data.replace("[SERVED]", "").strip()
                if player_name:
                    window.command_signal.execute.emit("set_served", player_name)
            elif "[BUZZ_ORDER]" in data:
                body = data.replace("[BUZZ_ORDER]", "").strip()
                if ":" in body:
                    try:
                        rank_str, player_name = body.split(":", 1)
                        player_name = player_name.strip()
                        rank = int(rank_str.strip())
                        if player_name:
                            window.command_signal.execute.emit("set_buzz_order", (player_name, rank))
                    except Exception:
                        pass
            elif data == "[CLEAR_BUZZ_ORDER]":
                window.command_signal.execute.emit("clear_buzz_order", None)
            elif data == "[CLEAR_SUBMITTED]":
                window.command_signal.execute.emit("clear_submitted", None)
            elif data == "[CLEAR_SERVED]":
                window.command_signal.execute.emit("clear_served", None)
            elif data.startswith("[PLAYER_BADGE]"):
                try:
                    payload = json.loads(data[len("[PLAYER_BADGE]"):])
                    player_name = str(payload.get("player", "")).strip()
                    key = str(payload.get("key", "")).strip()
                    text = str(payload.get("text", "")).strip()[:8]
                    priority = min(100, max(0, int(payload.get("priority", 50))))
                    crossed_out = bool(payload.get("crossed_out", False))
                    if player_name and key and text:
                        window.command_signal.execute.emit(
                            "set_player_badge",
                            (player_name, key, text, priority, crossed_out),
                        )
                except Exception as parse_err:
                    print(f"PLAYER_BADGE parse error: {parse_err}")
            elif data.startswith("[PLAYER_BADGE_CLEAR]"):
                try:
                    payload = json.loads(data[len("[PLAYER_BADGE_CLEAR]"):])
                    player_name = str(payload.get("player", "")).strip()
                    key = str(payload.get("key", "")).strip()
                    window.command_signal.execute.emit(
                        "clear_player_badge", (player_name, key)
                    )
                except Exception as parse_err:
                    print(f"PLAYER_BADGE_CLEAR parse error: {parse_err}")
            elif "[SKIP_GRANT]" in data:
                player_name = data.replace("[SKIP_GRANT]", "").strip()
                if player_name:
                    window.command_signal.execute.emit("set_skip_grant", player_name)
            elif data == "[SKIP_GRANT_CLEAR]":
                window.command_signal.execute.emit("clear_skip_grant", None)
            elif "[BUZZER_LOCK]" in data:
                player_name = data.replace("[BUZZER_LOCK]", "").strip()
                if player_name:
                    window.command_signal.execute.emit("set_buzzer_lock", player_name)
            elif "[BUZZER_UNLOCK]" in data:
                player_name = data.replace("[BUZZER_UNLOCK]", "").strip()
                if player_name:
                    window.command_signal.execute.emit("clear_buzzer_lock", player_name)
            elif data == "[BUZZER_LOCK_CLEAR]":
                window.command_signal.execute.emit("clear_buzzer_locks", None)
            elif data == "check_update":
                window.command_signal.execute.emit("check_update", None)
            elif data == "quit":
                window.command_signal.execute.emit("quit", None)
            elif "[EMOJI]" in data:
                try:
                    body = data.replace("[EMOJI]", "")
                    sep = body.index(":")
                    p_name = body[:sep].strip()
                    emoji = body[sep+1:].strip()
                    if p_name and emoji:
                        window.command_signal.execute.emit("spawn_emoji", (p_name, emoji))
                except Exception:
                    pass
            
            conn.close()
        except Exception as e:
            print(f"Socket command error: {e}")


# ========== MAIN ==========
def main():
    global DISPLAY_SCREEN_WIDTH, DISPLAY_SCREEN_HEIGHT
    
    print(f"Starting Universal Scoreboard v{VERSION}...")

    # Suppress Qt's DPI-context warning on Windows (the call fails because the
    # process DPI awareness was already set before Qt loaded; behavior is unaffected).
    os.environ.setdefault("QT_LOGGING_RULES", "qt.qpa.window=false")

    app = QApplication(sys.argv)
    app_icon = _get_scoreboard_icon()
    if not app_icon.isNull():
        app.setWindowIcon(app_icon)
    
    # Prevent app from quitting when last window closes (so settings dialog can close without quitting)
    app.setQuitOnLastWindowClosed(False)
    
    # Configure tooltip appearance and timing
    QToolTip.setFont(QFont('Arial', 10))
    # Note: Qt tooltip delay is controlled by the system. To change it programmatically,
    # you can install an event filter or use stylesheet, but the default ~700ms is standard.
    # The app.setStyleSheet can be used to style tooltips:
    app.setStyleSheet("""
        QToolTip {
            background-color: #2b2b2b;
            color: white;
            border: 1px solid #555;
            padding: 3px;
            border-radius: 3px;
        }
    """)
    
    # Initialize screen dimensions now that QApplication exists
    DISPLAY_SCREEN_WIDTH = QApplication.primaryScreen().size().width()
    DISPLAY_SCREEN_HEIGHT = QApplication.primaryScreen().size().height()
    
    window = ScoreboardWindow()
    if not app_icon.isNull():
        window.setWindowIcon(app_icon)
    window.show()

    # Clean up any leftover .old exe from a previous self-update
    if getattr(sys, 'frozen', False):
        _old_exe = sys.executable + ".old"
        try:
            if os.path.exists(_old_exe):
                os.remove(_old_exe)
        except OSError:
            pass

    # Auto-open the control panel if configured to open on startup
    if window.config['style'].get('control_panel_open', {}).get('selected', False):
        window.show_player_manager()
    
    # Start command listener in background
    command_thread = threading.Thread(target=listen_for_commands, args=(window,), daemon=True)
    command_thread.start()

    # Silently check for updates shortly after startup
    QTimer.singleShot(5000, lambda: window.check_for_update(silent_if_current=True))

    # Global keyboard shortcuts
    def on_release(key):
        if window.global_shortcuts_enabled:
            try:
                if key.char == 'a':
                    window.toggle_side()
                elif key.char == 'x':
                    window.toggle_extended_stats()
                elif key.char == 'w':
                    window.scale_window("out")
                elif key.char == 'z':
                    window.scale_window("in")
                elif key.char == 'q':
                    window.toggle_end_stats()
            except AttributeError:
                pass
    
    listener = keyboard.Listener(on_release=on_release)
    listener.start()
    
    print("\nHOW TO USE:")
    print("[Right-click]: Context Menu/Settings")
    print("[Left-click+Drag] Move window")
    print("[Arrow Keys](while window is selected): Move window")
    print("[Scroll]: Adjust transparency")
    print("[Right-click+Scroll]: Adjust size")
    print("[Right-click+Left-click]: Toggle extended stats")
    print("[Double Left-click]: Toggle end session stats")
    print("[Middle-click]: Toggle global keyboard shortcuts")
    print("[Double Middle-click]: Close")
    print("[Right-click Player]: Copy name to clipboard")
    print("[P](while window is selected): Toggle score popups")
    print("[C](while window is selected): Open control panel\n")
    print("GLOBAL KEYBOARD SHORTCUTS(Toggle with Middle-click):")
    print("[w]: Increase size([w]iden)")
    print("[z]: Decrease size([z]ip)")
    print("[a]: Toggle left or right alignment([a]lign)")
    print("[x]: Show extended stats(e[x]tend)")
    print("[q]: Toggle end session stats([q]uit)\n")
    print("Socket commands on port 5555")
    print("=" * 50)
    print("MARKDOWN RULES FORMATTING (when autoformat is ON):")
    print("  # text        Large heading (1.5x font)")
    print("  ## text       Subheading (1.2x font)")
    print("  ### text      Small heading (~1x font)")
    print("  #### text     Smaller than normal (0.77x), keeps scaling with more #")
    print("  **text**      Bold")
    print("  *text*        Italic")
    print("  __text__      Underline")
    print("  ~~text~~      Strikethrough")
    print("  - text        Bullet point (• text)")
    print("  > text        Indent one level (stackable: >> = two levels, etc.)")
    print("  Markers compose freely, e.g. # **__Title__** = large + bold + underline")
    print("  Indent + heading/inline: > ## **text** = indented subheading")
    print("=" * 50)
    
    sys.exit(app.exec())


if __name__ == '__main__':
    main()
