"""
╔══════════════════════════════════════════════╗
║  GRAND PALACE HOTEL  —  Luxury UI Edition    ║
║  Warm Gold + Mahogany  |  Rich Typography    ║
║  Requires: customtkinter >= 5.2  + Pillow    ║
╚══════════════════════════════════════════════╝
"""

import customtkinter as ctk
from tkinter import messagebox, Canvas
import tkinter as tk
import math, random

ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("blue")

# ── Luxury Palette ────────────────────────────────────────────────────────────
BG_DEEP       = "#1a0f0a"   # deep mahogany black
BG_PANEL      = "#2a1a10"   # warm brown panel
BG_CARD       = "#321f14"   # card surface
BG_INPUT      = "#261508"   # input bg
BORDER_DIM    = "#6b3f22"   # dim border
BORDER_GOLD   = "#c9922a"   # gold border
TEXT_GOLD     = "#f0c060"   # primary gold text
TEXT_CREAM    = "#f5e6c8"   # cream secondary
TEXT_MUTED    = "#9b7c5a"   # muted warm
ACCENT_GOLD   = "#d4a030"   # main gold accent
ACCENT_EMBER  = "#e05c20"   # ember orange
ACCENT_JADE   = "#2db38a"   # jade green
ACCENT_RUBY   = "#c0392b"   # ruby red
ACCENT_STEEL  = "#4a5568"   # steel gray

STATUS_RESERVED   = "Reserved"
STATUS_CHECKED_IN = "Checked-In"
DEFAULT_RATE      = 150

# ── Ornamental Canvas Banner ──────────────────────────────────────────────────
class OrnamentBanner(Canvas):
    """Draws a decorative Art-Deco banner with stars and lines."""
    def __init__(self, master, w=700, h=64, **kw):
        super().__init__(master, width=w, height=h,
                         bg=BG_DEEP, highlightthickness=0, **kw)
        self.w, self.h = w, h
        self._draw()

    def _draw(self):
        w, h = self.w, self.h
        cx = w // 2

        # Background subtle pattern — tiny diamond dots
        for x in range(0, w, 28):
            for y in range(0, h, 14):
                self.create_rectangle(x, y, x+1, y+1, fill="#3a1f0d", outline="")

        # Side lines
        for offset, col in [(0, BORDER_DIM), (2, BORDER_GOLD), (4, BORDER_DIM)]:
            self.create_line(0, offset, w, offset, fill=col, width=1)
            self.create_line(0, h-offset-1, w, h-offset-1, fill=col, width=1)

        # Central text
        self.create_text(cx, h//2, text="✦  GRAND PALACE HOTEL  ✦",
                         font=("Georgia", 18, "bold"),
                         fill=TEXT_GOLD)
        self.create_text(cx, h//2 + 18, text="HOSPITALITY MANAGEMENT SYSTEM",
                         font=("Georgia", 8),
                         fill=TEXT_MUTED)

        # Ornamental side flourishes
        for side in [-1, 1]:
            ox = cx + side * 220
            for r, col in [(18, BORDER_DIM), (14, BORDER_GOLD), (8, BG_PANEL)]:
                self.create_oval(ox-r, h//2-r, ox+r, h//2+r,
                                 outline=col, width=1, fill="")
            # 8-point star
            self._star8(ox, h//2, 10, TEXT_GOLD)

        # Corner diamond accents
        for cx2, cy2 in [(12, h//2), (w-12, h//2)]:
            self._diamond(cx2, cy2, 6, ACCENT_GOLD)

    def _star8(self, cx, cy, r, color):
        pts = []
        for i in range(16):
            angle = math.pi * i / 8 - math.pi/2
            radius = r if i % 2 == 0 else r * 0.45
            pts += [cx + radius*math.cos(angle), cy + radius*math.sin(angle)]
        self.create_polygon(pts, fill=color, outline="")

    def _diamond(self, cx, cy, r, color):
        self.create_polygon([cx, cy-r, cx+r, cy, cx, cy+r, cx-r, cy],
                            fill=color, outline="")


# ── Room Grid Canvas ──────────────────────────────────────────────────────────
class RoomGrid(Canvas):
    """Visual grid showing room occupancy at a glance."""
    ROOMS = [str(i) for i in range(101, 121)]

    def __init__(self, master, **kw):
        super().__init__(master, width=290, height=96,
                         bg=BG_CARD, highlightthickness=0, **kw)
        self.occupied = set()
        self._draw()

    def update_rooms(self, customers):
        self.occupied = {c["room"] for c in customers}
        self.delete("all")
        self._draw()

    def _draw(self):
        cols = 10
        cw, ch = 26, 22
        px, py = 6, 6
        self.create_text(px, 2, text="ROOM AVAILABILITY  (101–120)",
                         anchor="nw", font=("Georgia", 7), fill=TEXT_MUTED)
        for i, room in enumerate(self.ROOMS):
            col = i % cols
            row = i // cols
            x = px + col * cw
            y = py + 12 + row * ch
            color = ACCENT_RUBY if room in self.occupied else ACCENT_JADE
            self.create_rectangle(x, y, x+cw-3, y+ch-3,
                                  fill=color, outline=BG_DEEP, width=1)
            self.create_text(x + (cw-3)//2, y + (ch-3)//2,
                             text=room[-2:], font=("Georgia", 7, "bold"),
                             fill=BG_DEEP)
        # Legend
        lx = px
        ly = py + 12 + 2 * ch + 4
        self.create_rectangle(lx, ly, lx+10, ly+8, fill=ACCENT_JADE, outline="")
        self.create_text(lx+14, ly+4, text="Free", anchor="w",
                         font=("Georgia", 7), fill=TEXT_MUTED)
        self.create_rectangle(lx+46, ly, lx+56, ly+8, fill=ACCENT_RUBY, outline="")
        self.create_text(lx+60, ly+4, text="Occupied", anchor="w",
                         font=("Georgia", 7), fill=TEXT_MUTED)


# ── Decorative Divider Canvas ─────────────────────────────────────────────────
class GoldDivider(Canvas):
    def __init__(self, master, w=260, **kw):
        super().__init__(master, width=w, height=16,
                         bg=BG_PANEL, highlightthickness=0, **kw)
        cx = w // 2
        self.create_line(0, 8, cx-14, 8, fill=BORDER_GOLD, width=1)
        self.create_line(cx+14, 8, w, 8, fill=BORDER_GOLD, width=1)
        self.create_polygon([cx, 2, cx+6, 8, cx, 14, cx-6, 8],
                            fill=ACCENT_GOLD, outline="")


# ── Stat Card ─────────────────────────────────────────────────────────────────
class StatCard(ctk.CTkFrame):
    def __init__(self, master, icon, title, color, **kw):
        super().__init__(master, fg_color=BG_CARD, corner_radius=12,
                         border_width=1, border_color=BORDER_DIM, **kw)
        self.configure(width=148, height=90)
        self.grid_propagate(False)
        self.grid_columnconfigure(0, weight=1)

        ctk.CTkLabel(self, text=icon, font=("Segoe UI Emoji", 20),
                     text_color=color).grid(row=0, column=0, pady=(10, 0))
        self.val = ctk.CTkLabel(self, text="0",
                                font=("Georgia", 22, "bold"),
                                text_color=color)
        self.val.grid(row=1, column=0)
        ctk.CTkLabel(self, text=title, font=("Georgia", 9),
                     text_color=TEXT_MUTED).grid(row=2, column=0, pady=(0, 8))

    def set(self, v):
        self.val.configure(text=str(v))


# ── Badge ─────────────────────────────────────────────────────────────────────
class Badge(ctk.CTkLabel):
    COLORS = {
        STATUS_RESERVED:   (ACCENT_GOLD,  "#3a2000"),
        STATUS_CHECKED_IN: (ACCENT_JADE,  "#002a1a"),
    }
    def __init__(self, master, status, **kw):
        fg, bg = self.COLORS.get(status, (TEXT_MUTED, BG_CARD))
        super().__init__(master, text=f"  {status}  ",
                         font=("Georgia", 10, "bold"),
                         text_color=fg, fg_color=bg,
                         corner_radius=6, **kw)


# ── Guest Row ─────────────────────────────────────────────────────────────────
class GuestRow(ctk.CTkFrame):
    def __init__(self, master, customer, on_select, **kw):
        super().__init__(master, fg_color="transparent", corner_radius=8, **kw)
        self.configure(cursor="hand2")
        self.bind("<Button-1>", lambda e, c=customer: on_select(c))
        self.bind("<Enter>",    lambda e: self.configure(fg_color=BG_CARD))
        self.bind("<Leave>",    lambda e: self.configure(fg_color="transparent"))

        cols_def = [
            (customer["name"],           200, ("Georgia", 12, "bold"), TEXT_CREAM),
            (f"Rm {customer['room']}",   80,  ("Georgia", 11),         ACCENT_GOLD),
            (f"{customer['days']}d",     44,  ("Georgia", 11),         TEXT_MUTED),
        ]
        for ci, (txt, w, font, color) in enumerate(cols_def):
            lbl = ctk.CTkLabel(self, text=txt, font=font, text_color=color,
                               width=w, anchor="w")
            lbl.grid(row=0, column=ci, padx=(10 if ci == 0 else 3, 3), pady=7)
            for ev in ("<Button-1>", "<Enter>", "<Leave>"):
                lbl.bind(ev, lambda e, c=customer, ev2=ev: (
                    on_select(c) if "Button" in ev2 else
                    self.configure(fg_color=BG_CARD if "Enter" in ev2 else "transparent")
                ))

        badge = Badge(self, customer["status"])
        badge.grid(row=0, column=3, padx=(6, 10), pady=7)
        badge.bind("<Button-1>", lambda e, c=customer: on_select(c))


# ── Main Application ──────────────────────────────────────────────────────────
class HotelManager(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Grand Palace Hotel — Management System")
        self.geometry("1040x720")
        self.minsize(900, 620)
        self.configure(fg_color=BG_DEEP)

        self.customers = []
        self.rate_per_day = DEFAULT_RATE
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(0, weight=1)

        self._build_ui()
        self._refresh()

    # ── UI ────────────────────────────────────────────────────────────────────
    def _build_ui(self):
        root = ctk.CTkFrame(self, fg_color=BG_DEEP)
        root.grid(row=0, column=0, sticky="nsew", padx=20, pady=20)
        root.grid_columnconfigure(0, weight=0)
        root.grid_columnconfigure(1, weight=1)
        root.grid_rowconfigure(1, weight=1)

        # Top banner spans full width
        banner = OrnamentBanner(root, w=980, h=64)
        banner.grid(row=0, column=0, columnspan=2, sticky="ew",
                    pady=(0, 16))

        self._build_left(root)
        self._build_right(root)

    def _build_left(self, root):
        left = ctk.CTkFrame(root, fg_color=BG_PANEL, corner_radius=16,
                            border_width=1, border_color=BORDER_GOLD,
                            width=300)
        left.grid(row=1, column=0, sticky="ns", padx=(0, 16))
        left.grid_propagate(False)
        left.grid_columnconfigure(0, weight=1)

        # Room grid
        ctk.CTkLabel(left, text="", height=6).grid(row=0, column=0)
        self.room_grid = RoomGrid(left)
        self.room_grid.grid(row=1, column=0, padx=10, pady=(2, 0))

        GoldDivider(left, w=280).grid(row=2, column=0, pady=10)

        # Section label
        ctk.CTkLabel(left, text="✦  GUEST REGISTRATION  ✦",
                     font=("Georgia", 9), text_color=TEXT_MUTED
                     ).grid(row=3, column=0, pady=(0, 6))

        # Form
        form = ctk.CTkFrame(left, fg_color="transparent")
        form.grid(row=4, column=0, padx=16, sticky="ew")
        form.grid_columnconfigure(0, weight=1)

        self.entries = {}
        fields = [
            ("name", "👤  Guest Name",          "Full name…"),
            ("room", "🚪  Room Number",          "e.g. 101–120"),
            ("days", "📅  Duration (Days)",      "e.g. 3"),
        ]
        for i, (key, label, ph) in enumerate(fields):
            ctk.CTkLabel(form, text=label, font=("Georgia", 11),
                         text_color=TEXT_MUTED
                         ).grid(row=i*2, column=0, sticky="w", pady=(8, 1))
            e = ctk.CTkEntry(form, placeholder_text=ph,
                             fg_color=BG_INPUT,
                             border_color=BORDER_DIM,
                             border_width=1,
                             text_color=TEXT_CREAM,
                             font=("Georgia", 12),
                             height=36, corner_radius=8)
            e.grid(row=i*2+1, column=0, sticky="ew")
            self.entries[key] = e

        GoldDivider(left, w=280).grid(row=5, column=0, pady=10)

        # Rate
        rate_lbl_frame = ctk.CTkFrame(left, fg_color="transparent")
        rate_lbl_frame.grid(row=6, column=0, padx=16, sticky="ew")
        rate_lbl_frame.grid_columnconfigure(0, weight=1)
        ctk.CTkLabel(rate_lbl_frame, text="💰  Rate / Day ($)",
                     font=("Georgia", 11), text_color=TEXT_MUTED
                     ).grid(row=0, column=0, columnspan=2, sticky="w")
        self.rate_entry = ctk.CTkEntry(rate_lbl_frame,
                                       fg_color=BG_INPUT,
                                       border_color=BORDER_DIM, border_width=1,
                                       text_color=ACCENT_GOLD,
                                       font=("Georgia", 13, "bold"),
                                       height=34, corner_radius=8)
        self.rate_entry.insert(0, str(DEFAULT_RATE))
        self.rate_entry.grid(row=1, column=0, sticky="ew", padx=(0, 8), pady=(4, 0))
        ctk.CTkButton(rate_lbl_frame, text="Set", command=self._set_rate,
                      fg_color=ACCENT_STEEL, hover_color="#5a6580",
                      font=("Georgia", 11, "bold"),
                      width=50, height=34, corner_radius=8
                      ).grid(row=1, column=1, pady=(4, 0))

        GoldDivider(left, w=280).grid(row=7, column=0, pady=10)

        # Buttons
        btns = ctk.CTkFrame(left, fg_color="transparent")
        btns.grid(row=8, column=0, padx=14, sticky="ew")
        btns.grid_columnconfigure(0, weight=1)

        for i, (lbl, cmd, fg, hv) in enumerate([
            ("✦  Book Room",  self._add_customer, "#8a6010", "#b07820"),
            ("✔  Check-In",   self._check_in,     "#1a5c3a", "#206e46"),
            ("✖  Check-Out",  self._check_out,    "#7a1e1e", "#952424"),
            ("◌  Clear Form", self._clear_inputs, ACCENT_STEEL, "#5a6580"),
        ]):
            ctk.CTkButton(btns, text=lbl, command=cmd,
                          fg_color=fg, hover_color=hv,
                          font=("Georgia", 12, "bold"),
                          text_color=TEXT_CREAM,
                          height=38, corner_radius=8, anchor="w",
                          border_width=1, border_color=BORDER_DIM,
                          ).grid(row=i, column=0, sticky="ew", pady=4)

        ctk.CTkLabel(left, text="◈ Click any guest row to auto-fill room",
                     font=("Georgia", 9), text_color=TEXT_MUTED
                     ).grid(row=9, column=0, pady=(10, 14))

    def _build_right(self, root):
        right = ctk.CTkFrame(root, fg_color="transparent")
        right.grid(row=1, column=1, sticky="nsew")
        right.grid_columnconfigure(0, weight=1)
        right.grid_rowconfigure(1, weight=1)

        # Stat cards
        stats = ctk.CTkFrame(right, fg_color="transparent")
        stats.grid(row=0, column=0, sticky="ew", pady=(0, 14))
        for c in range(4):
            stats.grid_columnconfigure(c, weight=1)

        self.stat_total    = StatCard(stats, "🏨", "TOTAL GUESTS", TEXT_GOLD)
        self.stat_reserved = StatCard(stats, "🔖", "RESERVED",     ACCENT_GOLD)
        self.stat_checkin  = StatCard(stats, "🛎", "CHECKED-IN",   ACCENT_JADE)
        self.stat_revenue  = StatCard(stats, "💎", "REVENUE  $",   ACCENT_EMBER)

        for col, card in enumerate([self.stat_total, self.stat_reserved,
                                     self.stat_checkin, self.stat_revenue]):
            card.grid(row=0, column=col,
                      padx=(0 if col == 0 else 10, 0), sticky="ew")

        # Guest list panel
        panel = ctk.CTkFrame(right, fg_color=BG_PANEL, corner_radius=16,
                             border_width=1, border_color=BORDER_GOLD)
        panel.grid(row=1, column=0, sticky="nsew")
        panel.grid_columnconfigure(0, weight=1)
        panel.grid_rowconfigure(1, weight=1)

        # Table header
        hdr = ctk.CTkFrame(panel, fg_color=BG_CARD, corner_radius=10)
        hdr.grid(row=0, column=0, sticky="ew", padx=14, pady=(14, 0))
        for ci, (txt, w) in enumerate([
            ("GUEST NAME", 200), ("ROOM", 80), ("DAYS", 44), ("STATUS", 120)
        ]):
            ctk.CTkLabel(hdr, text=txt, font=("Georgia", 9, "bold"),
                         text_color=ACCENT_GOLD, width=w, anchor="w"
                         ).grid(row=0, column=ci,
                                padx=(10 if ci == 0 else 3, 3), pady=8)

        self.scroll = ctk.CTkScrollableFrame(
            panel, fg_color="transparent",
            scrollbar_button_color=BORDER_DIM,
            scrollbar_button_hover_color=ACCENT_GOLD,
        )
        self.scroll.grid(row=1, column=0, sticky="nsew", padx=14, pady=(6, 14))
        self.scroll.grid_columnconfigure(0, weight=1)

    # ── Logic ─────────────────────────────────────────────────────────────────
    def _get_room(self):
        r = self.entries["room"].get().strip()
        if not r:
            messagebox.showerror("Missing", "Please enter a Room Number.")
            return None
        return r

    def _find(self, room):
        return next((c for c in self.customers if c["room"] == room), None)

    def _set_rate(self):
        try:
            r = int(self.rate_entry.get().strip())
            if r <= 0: raise ValueError
            self.rate_per_day = r
            self._refresh()
            messagebox.showinfo("Rate Updated", f"Rate set to ${r}/day.")
        except ValueError:
            messagebox.showerror("Invalid", "Enter a positive whole number.")

    def _add_customer(self):
        name = self.entries["name"].get().strip()
        room = self.entries["room"].get().strip()
        days_raw = self.entries["days"].get().strip()
        if not all([name, room, days_raw]):
            messagebox.showerror("Missing Fields", "Please fill in all fields.")
            return
        try:
            days = int(days_raw)
            if days <= 0: raise ValueError
        except ValueError:
            messagebox.showerror("Invalid", "Days must be a positive number.")
            return
        if self._find(room):
            messagebox.showwarning("Occupied", f"Room {room} is already booked.")
            return
        self.customers.append({"name": name, "room": room,
                                "days": days, "status": STATUS_RESERVED})
        self._refresh()
        self._clear_inputs()
        messagebox.showinfo("✦ Booked", f"Room {room} reserved for {name}.")

    def _check_in(self):
        room = self._get_room()
        if not room: return
        cust = self._find(room)
        if not cust:
            messagebox.showinfo("Not Found", f"No booking for room {room}."); return
        if cust["status"] == STATUS_CHECKED_IN:
            messagebox.showinfo("Already In", f"{cust['name']} is checked in."); return
        cust["status"] = STATUS_CHECKED_IN
        self._refresh()
        messagebox.showinfo("✔ Checked In", f"{cust['name']} is now in room {room}.")

    def _check_out(self):
        room = self._get_room()
        if not room: return
        cust = self._find(room)
        if not cust:
            messagebox.showwarning("Not Found", f"No guest in room {room}."); return
        total = cust["days"] * self.rate_per_day
        if messagebox.askyesno("Checkout & Bill",
            f"Guest  :  {cust['name']}\n"
            f"Room   :  {cust['room']}\n"
            f"Days   :  {cust['days']}\n"
            f"Rate   :  ${self.rate_per_day}/day\n"
            f"━━━━━━━━━━━━━━━━━━\n"
            f"TOTAL  :  ${total:,}\n\nConfirm check-out?"):
            self.customers.remove(cust)
            self._refresh()
            self._clear_inputs()

    def _on_row_select(self, customer):
        self.entries["room"].delete(0, "end")
        self.entries["room"].insert(0, customer["room"])

    def _clear_inputs(self):
        for e in self.entries.values():
            e.delete(0, "end")

    def _refresh(self):
        reserved   = sum(1 for c in self.customers if c["status"] == STATUS_RESERVED)
        checked_in = sum(1 for c in self.customers if c["status"] == STATUS_CHECKED_IN)
        revenue    = sum(c["days"] * self.rate_per_day
                         for c in self.customers if c["status"] == STATUS_CHECKED_IN)

        self.stat_total.set(len(self.customers))
        self.stat_reserved.set(reserved)
        self.stat_checkin.set(checked_in)
        self.stat_revenue.set(f"{revenue:,}")

        self.room_grid.update_rooms(self.customers)

        for w in self.scroll.winfo_children():
            w.destroy()

        if not self.customers:
            ctk.CTkLabel(self.scroll,
                         text="✦  No reservations yet  —  register a guest on the left",
                         font=("Georgia", 13), text_color=TEXT_MUTED
                         ).grid(row=0, column=0, pady=40)
            return

        for i, cust in enumerate(self.customers):
            row = GuestRow(self.scroll, cust, self._on_row_select)
            row.grid(row=i, column=0, sticky="ew", pady=3, padx=4)


# ── Entry ─────────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    app = HotelManager()
    app.mainloop()