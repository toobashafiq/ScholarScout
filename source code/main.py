# =====================================================
# MAIN.PY
# =====================================================

import os
import webbrowser
import threading
import concurrent.futures
import tkinter as tk
from tkinter import ttk, messagebox
import time
import matplotlib.pyplot as plt
from tksheet import Sheet
from load_deadline import load_deadline
from load_eligibility import load_eligibility

import scraper
import parser
import saver

from config import SCRAPE_URLS, CSV_FILE

# Index of the "Link" column in the sheet (0-based)
LINK_COLUMN_INDEX = 5


class ScholarshipFinder:

    def __init__(self, root):

        self.root = root

        self.root.title(
            "🎓 Scholarship Finder System"
        )

        self.root.geometry(
            "1500x800"
        )

        self.root.configure(
            bg="#F1F5F9"
        )


        self.create_style()

        self.create_header()

        self.create_sidebar()

        self.create_table()

        self.create_statusbar()
        self.loading_label = tk.Label(
            self.root,
            text="",
            font=("Arial", 18, "bold"),
            fg="#2563EB",
            bg="#F1F5F9"
        )

        self.loading_label.place(relx=0.55, rely=0.5, anchor="center")
        self.loading_label.place_forget()

        self.show_all_data()



    # =====================================================
    # STYLE
    # =====================================================
    def create_style(self):

        style = ttk.Style()

        style.theme_use("clam")


        # Progressbar style for consistency (used elsewhere if needed)
        style.configure("Blue.Horizontal.TProgressbar", troughcolor="#FFFFFF", background="#2563EB")

    def create_gradient_button(self, parent, text, command, width=130, height=36, font=("Arial",11,"bold")):
        """Create a canvas-based button with a horizontal gradient and hover gradient.
        Returns the Canvas widget. Clicking invokes command().
        """
        normal_colors = ["#1E3A8A", "#2563EB", "#3B82F6"]
        hover_colors = ["#1D4ED8", "#2563EB", "#60A5FA"]
        pressed_colors = ["#172554", "#1D4ED8", "#2563EB"]

        c = tk.Canvas(parent, width=width, height=height, highlightthickness=0, bd=0, bg=parent.cget('bg'))

        def hex_to_rgb(h):
            return tuple(int(h[i:i+2], 16) for i in (1, 3, 5))

        def draw_gradient(colors):
            c.delete("grad")
            w = max(1, int(c.winfo_width()))
            h = max(1, int(c.winfo_height()))
            stops = len(colors) - 1
            for x in range(w):
                if w > 1:
                    pos = x / float(w - 1)
                else:
                    pos = 0.0
                if stops > 0:
                    seg = min(int(pos * stops), stops - 1)
                    seg_start = seg / stops
                    seg_pos = (pos - seg_start) * stops
                else:
                    seg = 0
                    seg_pos = 0
                c1 = colors[seg]
                c2 = colors[seg + 1] if seg + 1 < len(colors) else colors[seg]
                r1, g1, b1 = hex_to_rgb(c1)
                r2, g2, b2 = hex_to_rgb(c2)
                r = int(r1 + (r2 - r1) * seg_pos)
                g = int(g1 + (g2 - g1) * seg_pos)
                b = int(b1 + (b2 - b1) * seg_pos)
                color = f"#{r:02x}{g:02x}{b:02x}"
                c.create_line(x, 0, x, h, fill=color, tags=("grad",))
            c.tag_raise("label")

        lbl = c.create_text(width//2, height//2, text=text, fill="white", font=font, tags=("label",))

        def on_enter(event):
            draw_gradient(hover_colors)
            c.config(cursor="hand2")

        def on_leave(event):
            draw_gradient(normal_colors)
            c.config(cursor="")

        def on_press(event):
            draw_gradient(pressed_colors)
            c.move("label", 1, 1)

        def on_release(event):
            draw_gradient(hover_colors)
            c.move("label", -1, -1)

            try:
                command()
            except TypeError:
                command(event)

        c.bind("<Enter>", on_enter)
        c.bind("<Leave>", on_leave)
        c.bind("<ButtonPress-1>", on_press)
        c.bind("<ButtonRelease-1>", on_release)
        c.bind("<Configure>", lambda e: draw_gradient(normal_colors))

        draw_gradient(normal_colors)
        return c

    def show_loading(self, text):

        self.loading_label.config(text=text)

        self.loading_label.place(
            relx=0.55,
            rely=0.5,
            anchor="center"
        )

        self.root.update()


    def hide_loading(self):

        self.loading_label.place_forget()

    # =====================================================
    # HEADER TITLE
    # =====================================================

    def create_header(self):

        # Header implemented with a Canvas to draw a horizontal gradient and centered title
        self.header_canvas = tk.Canvas(self.root, height=90, highlightthickness=0)
        self.header_canvas.pack(fill="x")

        def draw_gradient(event=None):
            self.header_canvas.delete("gradient")
            width = max(self.header_canvas.winfo_width(), 1)
            height = max(self.header_canvas.winfo_height(), 1)
            colors = ["#0F172A", "#1E3A8A", "#2563EB", "#38BDF8"]
            stops = len(colors) - 1
            for x in range(width):
                if width > 1:
                    pos = x / float(width - 1)
                else:
                    pos = 0.0
                if stops > 0:
                    seg = min(int(pos * stops), stops - 1)
                    seg_start = seg / stops
                    seg_pos = (pos - seg_start) * stops
                else:
                    seg = 0
                    seg_pos = 0
                c1 = colors[seg]
                c2 = colors[seg + 1] if seg + 1 < len(colors) else colors[seg]
                def hex_to_rgb(h):
                    return tuple(int(h[i:i+2], 16) for i in (1, 3, 5))
                r1, g1, b1 = hex_to_rgb(c1)
                r2, g2, b2 = hex_to_rgb(c2)
                r = int(r1 + (r2 - r1) * seg_pos)
                g = int(g1 + (g2 - g1) * seg_pos)
                b = int(b1 + (b2 - b1) * seg_pos)
                color = f"#{r:02x}{g:02x}{b:02x}"
                self.header_canvas.create_line(x, 0, x, height, fill=color, tags=("gradient",))

            # centered title
            title_text = "🎓 ScholarScout"
            title_font = ("Segoe UI", 34, "bold")
            if not self.header_canvas.find_withtag("title"):
                self.header_canvas.create_text(width//2, height//2, text=title_text, fill="white", font=title_font, tags=("title",))
            else:
                self.header_canvas.coords("title", width//2, height//2)
                self.header_canvas.itemconfig("title", text=title_text, font=title_font, fill="white")

            self.header_canvas.tag_raise("title")

        self.header_canvas.bind("<Configure>", draw_gradient)
        # initial draw
        self.header_canvas.after(10, lambda: draw_gradient(None))


    # =====================================================
    # SIDEBAR
    # =====================================================

    def create_sidebar(self):


        self.sidebar = tk.Frame(

            self.root,

            bg="#1E293B",

            width=150

        )


        self.sidebar.pack(

            side="left",

            fill="y"

        )


        menu = [

            ("🔍 Scrape Data", self.scrape_data),

            ("📋 Show All", self.show_all_data),

            ("🌍 Filter Country", self.filter_popup),

            ("📅 Deadlines", self.load_deadlines),

            ("✅ Eligibility", self.load_eligibility),

            ("📊 Statistics", self.show_statistics),

            ("❌ Exit", self.root.destroy)

        ]



        for text, command in menu:

            btn_canvas = self.create_gradient_button(self.sidebar, text, command, width=150, height=36, font=("Arial",11,"bold"))
            btn_canvas.pack(pady=10, padx=10)

# =====================================================
# TABLE
# =====================================================

    def create_table(self):

        frame = tk.Frame(
            self.root,
            bg="#FFFFFF"
        )

        frame.pack(
            side="left",
            fill="both",
            expand=True,
            padx=10,
            pady=10
        )

        columns = (
            "ID",
            "Scholarship",
            "Country",
            "Deadline",
            "Eligibility",
            "Link"
        )

        frame.update_idletasks()

        self.sheet = Sheet(
            frame,
            headers=list(columns),
            height=650,
            theme="light blue",
            show_row_index=False,
            show_header=True,
            show_x_scrollbar=True,
            show_y_scrollbar=True,
            header_bg="#0F172A",
            header_fg="white",
            header_font=("Arial", 10, "bold"),
            font=("Arial", 10, "normal"),
            row_height=45,
            default_column_width=120,
            show_vertical_grid=True,
            show_horizontal_grid=True,
            table_grid_fg="#D9E4F0",
            table_bg="#FFFFFF",
            alternate_color="#F8FAFC"
        )

        self.sheet.pack(
            side="left",
            fill="both",
            expand=True
        )

        # Bind directly on the table's drawing canvas (MT) so event coordinates line up.
        # Single click on the Link column opens the hyperlink in the browser.
        self.sheet.MT.bind("<Button-1>", self.on_sheet_click)

        # Show a hand cursor while hovering over the Link column so it reads as clickable.
        # Bind directly on the table's drawing canvas (MT) so event coordinates line up.
        self.sheet.MT.bind("<Motion>", self.on_sheet_motion, add="+")

    def style_link_column(self):
        """Give the Link column a hyperlink-like appearance (blue text)."""
        try:
            self.sheet.highlight_columns(
                columns=[LINK_COLUMN_INDEX],
                fg="#2563EB",
                redraw=True
            )
        except Exception:
            pass

    def on_sheet_motion(self, event):
        try:
            col = self.sheet.identify_column(event=event)
        except Exception:
            col = None

        if col == LINK_COLUMN_INDEX:
            self.sheet.MT.config(cursor="hand2")
        else:
            self.sheet.MT.config(cursor="")

    def on_sheet_click(self, event):
        try:
            row = self.sheet.identify_row(event=event)
            col = self.sheet.identify_column(event=event)

            if col != LINK_COLUMN_INDEX:
                return

            link = self.sheet.get_cell_data(row, col)

            if link and str(link).startswith("http"):
                webbrowser.open_new_tab(str(link))

        except Exception as e:
            print(e)

    def populate_sheet(self, df):
        rows = []
        for index, row in df.iterrows():
            rows.append(
                (
                    index + 1,
                    row["Scholarship"],
                    row["Country"],
                    row["Deadline"],
                    row["Eligibility"],
                    row["Link"]
                )
            )

        self.sheet.set_sheet_data(rows)

        # Fixed column widths
        self.sheet.set_column_widths([40, 420, 180, 180, 420, 560])

        self.style_link_column()

    # =====================================================
    # STATUS
    # =====================================================

    def create_statusbar(self):
        # Kept as an internal (non-visible) widget so background progress
        # updates elsewhere in the app still work without raising errors.
        # It is intentionally NOT packed, so nothing shows on screen.
        self.status = tk.Label(

            self.root,

            text="Ready",

            bd=1,

            relief="sunken",

            anchor="w",

            bg="#2563EB",

            fg="white"

        )

    
    def fetch_field_concurrently(self, field_name, loader, max_workers=8):
        """Fetch values for a CSV field by visiting each scholarship link concurrently.
        Runs in a background thread and updates the status label as progress proceeds.
        """
        if not os.path.exists(CSV_FILE):
            return

        df = saver.load_csv(CSV_FILE)
        tasks = []
        for idx, row in df.iterrows():
            link = str(row.get("Link", "")).strip()
            if link.startswith("http"):
                tasks.append((idx, link))

        total = len(tasks)
        if total == 0:
            return

        def worker():
            try:
                with concurrent.futures.ThreadPoolExecutor(max_workers=max_workers) as exc:
                    future_to_idx = {exc.submit(loader, link): idx for idx, link in tasks}
                    done = 0
                    for future in concurrent.futures.as_completed(future_to_idx):
                        idx = future_to_idx[future]
                        try:
                            value = future.result()
                        except Exception:
                            value = ""
                        df.at[idx, field_name] = value
                        done += 1
                        # update status on main thread
                        try:
                            self.root.after(0, lambda d=done, t=total, f=field_name: self.status.config(text=f"Loading {f}... {d}/{t}"))
                        except Exception:
                            pass
                saver.save_to_csv(df, CSV_FILE)
                # refresh UI on main thread
                try:
                    self.root.after(0, self.show_all_data)
                    self.root.after(0, self.hide_loading)
                    self.root.after(0, lambda: self.status.config(text="Ready"))
                except Exception:
                    pass
            except Exception:
                # on unexpected error, set status back to Ready
                try:
                    self.root.after(0, self.hide_loading)
                    self.root.after(0, lambda: self.status.config(text="Ready"))
                except Exception:
                    pass

        threading.Thread(target=worker, daemon=True).start()




    # =====================================================
    # SCRAPE MULTIPLE WEBSITES
    # =====================================================

    def scrape_data(self):
        self.show_loading("Scraping Scholarships...")
        try:
            start = time.time()

            all_data = []

            for url in SCRAPE_URLS:
                website_start = time.time()
                print("Scraping:", url)
                data = scraper.fetch_scholarships(url)
                print(
                    "Finished:",
                    url,
                    "Time:",
                    round(time.time() - website_start, 2),
                    "seconds"
                )
                all_data.extend(data)

            cleaned = parser.clean_data(all_data)
            saver.save_to_csv(cleaned, CSV_FILE)
            self.show_all_data()
            print(
                "TOTAL TIME:",
                round(time.time() - start, 2),
                "seconds"
            )
            self.hide_loading()
            messagebox.showinfo("Success", "Scholarships scraped successfully")
        except Exception as e:
            self.hide_loading()
            messagebox.showerror("Error", str(e))



    # =====================================================
    # elegiblity
    # ===================================================
    def load_eligibility(self):
        # Fetch eligibility values concurrently to speed up the process
        if not os.path.exists(CSV_FILE):
            messagebox.showerror("Error", "CSV file not found.")
            return
        self.show_loading("Loading Eligibility...")
        self.fetch_field_concurrently("Eligibility", load_eligibility, max_workers=8)
    
    # =====================================================
    # deadline
    # =====================================================
   
    def load_deadlines(self):
        # Fetch deadline values concurrently to speed up the process
        if not os.path.exists(CSV_FILE):
            messagebox.showerror("Error", "CSV file not found.")
            return
        self.show_loading("Loading Deadlines...")
        self.fetch_field_concurrently("Deadline", load_deadline, max_workers=8)

    # =====================================================
    # SHOW DATA
    # =====================================================

    def show_all_data(self):

        if not os.path.exists(
            CSV_FILE
        ):

            return

        df = saver.load_csv(
            CSV_FILE
        )

        self.populate_sheet(df)




    # =====================================================
    # FILTER
    # =====================================================

    def filter_popup(self):

        if not os.path.exists(CSV_FILE):
            messagebox.showerror("Error", "CSV file not found.")
            return

        popup = tk.Toplevel(
            self.root
        )

        popup.title(
            "Filter Country"
        )

        popup.geometry(
            "300x150"
        )


        entry = tk.Entry(
            popup
        )

        entry.pack(
            pady=20
        )



        def apply():


            country = entry.get().lower()


            df = saver.load_csv(
                CSV_FILE
            )


            result = df[
                df["Country"]
                .str.lower()
                .str.contains(country)
            ]



            self.populate_sheet(result)
            popup.destroy()



        apply_btn = self.create_gradient_button(popup, "Apply", apply, width=100, height=32, font=("Arial",10,"bold"))
        apply_btn.pack(pady=5)



    # =====================================================
    # STATISTICS
    # =====================================================

    def show_statistics(self):

        if not os.path.exists(CSV_FILE):
            messagebox.showerror("Error", "CSV file not found.")
            return

        df = saver.load_csv(CSV_FILE)

        if df.empty:
            messagebox.showwarning("Warning", "No data found.")
            return

        stats = (
            df["Country"]
            .replace("Unknown", "Other")
            .value_counts()
            .head(10)
        )

        plt.figure(figsize=(10, 6))

        colors = [
            "#1abc9c",
            "#3498db",
            "#9b59b6",
            "#e67e22",
            "#e74c3c",
            "#2ecc71",
            "#f1c40f",
            "#34495e",
            "#16a085",
            "#8e44ad"
        ]

        bars = plt.bar(
            stats.index,
            stats.values,
            color=colors[:len(stats)]
        )

        plt.title(
            "Scholarships by Country",
            fontsize=18,
            fontweight="bold"
        )

        plt.xlabel("Country", fontsize=12)
        plt.ylabel("Number of Scholarships", fontsize=12)

        plt.xticks(rotation=30, ha="right")
        plt.grid(axis="y", linestyle="--", alpha=0.4)

        for bar in bars:
            height = bar.get_height()
            plt.text(
                bar.get_x() + bar.get_width()/2,
                height + 0.1,
                str(int(height)),
                ha="center",
                fontweight="bold"
            )

        plt.tight_layout()
        plt.show()

    #===================================
    # OPEN LINK
    # =====================================================
    # Handled by on_sheet_click() above via the table canvas double-click binding.




# =====================================================
# RUN
# =====================================================

root = tk.Tk()

app = ScholarshipFinder(root)

root.mainloop()