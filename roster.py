import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import Rectangle
import numpy as np
from arabic_reshaper import reshape
from bidi.algorithm import get_display
from datetime import datetime, date, timedelta
import calendar
import tkinter as tk
from tkinter import ttk, messagebox
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import matplotlib.font_manager as fm

# Try to use Boutros font if available, otherwise use default
try:
    # You may need to adjust the font name based on your installed Boutros font
    # Common variations: 'Boutros', 'Boutros Ads', 'Boutros Simple', etc.
    plt.rcParams['font.family'] = 'Boutros'
except:
    print("Boutros font not found, using default Arabic font")
    # Fallback to common Arabic fonts
    try:
        plt.rcParams['font.family'] = 'Arial'
    except:
        pass


# Function to properly display Arabic text
def arabic_text(text):
    return get_display(reshape(text))


# Configuration
roster_type = {
    0: 'C',
    1: 'A',
    2: 'R'
}

# Color mapping
colors = {
    0: '#3B82F6',  # Blue for C
    1: '#10B981',  # Green for A
    2: '#F97316'  # Orange for R
}

workers = [
    "محمد بخيت",
    "احمد عبد الفتاح",
    "احمد مصطفى",
    "محمد دسوقي",
    "علاء يس",
    "عاشور السيد",  # Fixed: Added missing comma
    "وليد شحاتة"
]

# Arabic month names
arabic_months = {
    1: "يناير", 2: "فبراير", 3: "مارس", 4: "أبريل",
    5: "مايو", 6: "يونيو", 7: "يوليو", 8: "أغسطس",
    9: "سبتمبر", 10: "أكتوبر", 11: "نوفمبر", 12: "ديسمبر"
}

# Arabic day names
arabic_days = {
    0: "الإثنين",      # Monday
    1: "الثلاثاء",     # Tuesday
    2: "الأربعاء",     # Wednesday
    3: "الخميس",       # Thursday
    4: "الجمعة",       # Friday
    5: "السبت",        # Saturday
    6: "الأحد"         # Sunday
}

w_size = 7
GEN_START_DATE = date(2025, 12, 1)

def day_stream(limit_days=1000):
    """Generate sequential days starting from 1 Dec 2025."""
    current = GEN_START_DATE
    for _ in range(limit_days):
        yield current
        current += timedelta(days=1)

def get_days_for_month(month, year, limit_days=1000):
    target_start = date(year, month, 1)
    target_end = date(year, month, calendar.monthrange(year, month)[1])

    days_list = []
    skipped_count = 0
    found_start = False

    for d in day_stream(limit_days):
        if d < target_start:
            skipped_count += 1
        elif target_start <= d <= target_end:
            if not found_start:
                found_start = True
            days_list.append(d)
        elif d > target_end:
            break

    return days_list, skipped_count

def generate_roster_8(start_month, start_year, num_days=None, skipped_days=None, limit_days=1000):
    """Generate roster with 8 workers (2C configuration)"""
    local_workers = workers.copy()
    local_workers.append('وائل ثروت')

    if num_days is None:
        num_days = calendar.monthrange(start_year, start_month)[1]
    roster = []
    cnt_c = [0] * 8

    for day in range(0, limit_days):
        roster.append([-1] * 8)

        if day == 0:
            roster[day][0] = 0
            roster[day][1] = 0
            roster[day][2] = 1
            roster[day][3] = 1
            roster[day][4] = 1
            roster[day][5] = 1
            roster[day][6] = 1
            roster[day][7] = 1
            cnt_c[0] = 1
            cnt_c[1] = 1
        elif day == 1:
            roster[day][0] = 2
            roster[day][1] = 2
            roster[day][2] = 0
            roster[day][3] = 0
            roster[day][4] = 1
            roster[day][5] = 1
            roster[day][6] = 2
            roster[day][7] = 2
            cnt_c[2] = 1
            cnt_c[3] = 1
        else:
            for w in range(0, 8):
                if roster[day - 1][w] == 0 or roster[day - 1][w] == 1:
                    roster[day][w] = 2
            rem = []
            for w in range(0, 8):
                if roster[day][w] != -1:
                    continue
                rem.append(w)

            sorted_indices = sorted(rem, key=lambda i: cnt_c[i])
            roster[day][sorted_indices[0]] = 0
            roster[day][sorted_indices[1]] = 0
            roster[day][sorted_indices[2]] = 1
            roster[day][sorted_indices[3]] = 1
            cnt_c[sorted_indices[0]] += 1
            cnt_c[sorted_indices[1]] += 1

    return roster[skipped_days: skipped_days + num_days], local_workers

def generate_roster_7_2c(start_month, start_year, num_days=None, skipped_days=None, limit_days=1000):
    """Generate roster with 7 workers (2C configuration)"""
    if num_days is None:
        num_days = calendar.monthrange(start_year, start_month)[1]
    roster = []
    cnt_c = [0] * 7

    for day in range(0, limit_days):
        roster.append([-1] * 7)

        if day == 0:
            roster[day][0] = 0
            roster[day][1] = 0
            roster[day][2] = 1
            roster[day][3] = 1
            roster[day][4] = 1
            roster[day][5] = 1
            roster[day][6] = 1
            cnt_c[0] = 1
            cnt_c[1] = 1
        elif day == 1:
            roster[day][0] = 2
            roster[day][1] = 2
            roster[day][2] = 0
            roster[day][3] = 0
            roster[day][4] = 1
            roster[day][5] = 1
            roster[day][6] = 2
            cnt_c[2] = 1
            cnt_c[3] = 1
        else:
            for w in range(0, 7):
                if roster[day - 1][w] == 0:
                    roster[day][w] = 2
            for w in range(0, 7):
                if roster[day][w] != -1:
                    continue
                if roster[day - 1][w] == 2 and roster[day - 2][w] == 1:
                    roster[day][w] = 0
                    cnt_c[w] += 1
                    break
            for w in range(0, 7):
                if roster[day][w] != -1:
                    continue
                if roster[day - 1][w] == 2:
                    roster[day][w] = 1

            options = []
            for w in range(0, 7):
                if roster[day][w] != -1:
                    continue
                if roster[day - 1][w] == 1:
                    options.append(w)

            if cnt_c[options[0]] < cnt_c[options[1]]:
                roster[day][options[0]] = 0
                roster[day][options[1]] = 2
                cnt_c[options[0]] += 1
            else:
                roster[day][options[1]] = 0
                roster[day][options[0]] = 2
                cnt_c[options[1]] += 1

    return roster[skipped_days: skipped_days + num_days], workers

def generate_roster_7_1c(start_month, start_year, num_days=None, skipped_days=None, limit_days=1000):
    """Generate roster with 7 workers (1C configuration) with balanced distribution"""
    if num_days is None:
        num_days = calendar.monthrange(start_year, start_month)[1]

    roster = []
    cnt_c = [0] * 7  # Track C shifts per worker
    cnt_r = [0] * 7  # Track R shifts per worker
    cnt_a = [0] * 7  # Track A shifts per worker

    for day in range(0, limit_days):
        roster.append([-1] * 7)

        if day == 0:
            # Initial day: assign one C
            roster[day][0] = 0
            cnt_c[0] += 1
            for w in range(1, 7):
                roster[day][w] = 1
                cnt_a[w] += 1
        elif day == 1:
            # Day 1: previous C gets R, assign new C
            roster[day][0] = 2
            cnt_r[0] += 1
            roster[day][1] = 0
            cnt_c[1] += 1
            for w in range(2, 7):
                roster[day][w] = 1
                cnt_a[w] += 1
        else:
            # Find who worked C yesterday
            yesterday_c = -1
            for w in range(7):
                if roster[day - 1][w] == 0:
                    yesterday_c = w
                    break

            # Yesterday's C gets R today
            if yesterday_c != -1:
                roster[day][yesterday_c] = 2
                cnt_r[yesterday_c] += 1

            # Find eligible workers for C (not assigned yet, not yesterday's C)
            eligible_for_c = []
            for w in range(7):
                if roster[day][w] == -1 and w != yesterday_c:
                    # Check if they had R yesterday (R->A->R cycle)
                    if roster[day - 1][w] == 2:
                        continue  # Skip, they need A first
                    eligible_for_c.append(w)

            # Among eligible, choose the one with least C shifts
            if eligible_for_c:
                next_c = min(eligible_for_c, key=lambda w: cnt_c[w])
                roster[day][next_c] = 0
                cnt_c[next_c] += 1

            # Assign remaining workers
            for w in range(7):
                if roster[day][w] != -1:
                    continue

                # If they had R yesterday, give them A
                if roster[day - 1][w] == 2:
                    roster[day][w] = 1
                    cnt_a[w] += 1
                # If they had A yesterday, give them R
                elif roster[day - 1][w] == 1:
                    roster[day][w] = 2
                    cnt_r[w] += 1

    return roster[skipped_days: skipped_days + num_days], workers


class RosterApp:
    def __init__(self, root):
        self.root = root
        self.root.title(arabic_text("Roster"))
        self.root.geometry("1000x700")

        # Roster generation functions
        self.roster_functions = {
            "8 Workers (2C)": generate_roster_8,
            "7 Workers (2C)": generate_roster_7_2c,
            "7 Workers (1C)": generate_roster_7_1c
        }

        self.create_widgets()

    def create_widgets(self):
        # Control Frame
        control_frame = ttk.Frame(self.root, padding="10")
        control_frame.pack(side=tk.TOP, fill=tk.X)

        # Roster Type Selection
        ttk.Label(control_frame, text="Roster Type:", font=('Arial', 10, 'bold')).grid(row=0, column=0, padx=5, pady=5, sticky=tk.W)
        self.roster_type_var = tk.StringVar(value="7 Workers (2C)")
        roster_type_combo = ttk.Combobox(control_frame, textvariable=self.roster_type_var,
                                         values=list(self.roster_functions.keys()),
                                         state='readonly', width=20)
        roster_type_combo.grid(row=0, column=1, padx=5, pady=5)

        # Month Selection
        ttk.Label(control_frame, text="Month:", font=('Arial', 10, 'bold')).grid(row=0, column=2, padx=5, pady=5, sticky=tk.W)
        self.month_var = tk.IntVar(value=12)
        month_combo = ttk.Combobox(control_frame, textvariable=self.month_var,
                                   values=list(range(1, 13)),
                                   state='readonly', width=10)
        month_combo.grid(row=0, column=3, padx=5, pady=5)

        # Year Selection
        ttk.Label(control_frame, text="Year:", font=('Arial', 10, 'bold')).grid(row=0, column=4, padx=5, pady=5, sticky=tk.W)
        self.year_var = tk.IntVar(value=2025)
        year_combo = ttk.Combobox(control_frame, textvariable=self.year_var,
                                  values=list(range(2025, 2031)),
                                  state='readonly', width=10)
        year_combo.grid(row=0, column=5, padx=5, pady=5)

        # Generate Button
        generate_btn = ttk.Button(control_frame, text="Generate Roster",
                                  command=self.generate_roster)
        generate_btn.grid(row=0, column=6, padx=20, pady=5)

        # Print Button
        self.print_btn = ttk.Button(control_frame, text="Print",
                                    command=self.print_roster, state='disabled')
        self.print_btn.grid(row=0, column=7, padx=5, pady=5)

        # Canvas Frame
        self.canvas_frame = ttk.Frame(self.root)
        self.canvas_frame.pack(side=tk.TOP, fill=tk.BOTH, expand=True, padx=10, pady=10)

        # Store current figure for printing
        self.current_fig = None
        self.current_dates = None

    def generate_roster(self):
        try:
            month = self.month_var.get()
            year = self.year_var.get()
            roster_type = self.roster_type_var.get()

            # Clear previous canvas
            for widget in self.canvas_frame.winfo_children():
                widget.destroy()

            # Get the selected roster generation function
            generate_func = self.roster_functions[roster_type]

            # Get days for the month
            days_list, skipped_days = get_days_for_month(month, year, 1500)

            if not days_list:
                messagebox.showerror("Error", "No generated days fall inside this month/year!")
                return

            # Generate roster
            roster, worker_list = generate_func(month, year, len(days_list), skipped_days)

            # Store dates for visualization
            self.current_dates = days_list

            # Create visualization
            self.visualize_roster(month, year, roster, worker_list, days_list)

            # Enable print button
            self.print_btn.config(state='normal')

        except Exception as e:
            messagebox.showerror("Error", f"An error occurred: {str(e)}")

    def print_roster(self):
        """Print or save the current roster to PDF"""
        if self.current_fig is None:
            messagebox.showwarning("Warning", "Please generate a roster first!")
            return

        try:
            from tkinter import filedialog

            # Ask user where to save
            month = self.month_var.get()
            year = self.year_var.get()
            month_name = arabic_months[month]
            default_filename = f"roster_{month_name}_{year}.pdf"

            filename = filedialog.asksaveasfilename(
                defaultextension=".pdf",
                filetypes=[("PDF files", "*.pdf"), ("PNG files", "*.png"), ("All files", "*.*")],
                initialfile=default_filename
            )

            if filename:
                self.current_fig.savefig(filename, dpi=300, bbox_inches='tight')
                messagebox.showinfo("Success", f"Roster saved to:\n{filename}")

        except Exception as e:
            messagebox.showerror("Error", f"Failed to save file: {str(e)}")

    def visualize_roster(self, month, year, roster, worker_list, days_list):
        size = len(roster)

        # Create figure
        fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(14, 10),
                                       gridspec_kw={'height_ratios': [3, 1]})

        # Main schedule table
        ax1.set_xlim(0, len(worker_list) + 1.5)  # Extra space for day labels
        ax1.set_ylim(0, size + 1)
        ax1.invert_yaxis()

        # Draw cells
        for day_idx in range(size):
            for worker_idx in range(len(worker_list)):
                shift_type = roster[day_idx][worker_idx]
                color = colors[shift_type]

                rect = Rectangle((worker_idx + 1.5, day_idx + 1), 1, 1,
                                 facecolor=color, edgecolor='white', linewidth=2)
                ax1.add_patch(rect)

                ax1.text(worker_idx + 2, day_idx + 1.5, roster_type[shift_type],
                         ha='center', va='center', fontsize=10, fontweight='bold', color='white')

        # Add date and day of week labels
        month_name = arabic_months[month]
        for day_idx in range(size):
            current_date = days_list[day_idx]
            day_of_week = arabic_days[current_date.weekday()]

            # Date label
            ax1.text(0.5, day_idx + 1.5, arabic_text(f'{day_idx + 1}'),
                     ha='center', va='center', fontsize=9, fontweight='bold')

            # Day of week label
            ax1.text(1, day_idx + 1.5, arabic_text(day_of_week),
                     ha='center', va='center', fontsize=8, fontweight='normal')

        # Add worker names
        for worker_idx, worker in enumerate(worker_list):
            ax1.text(worker_idx + 2, 0.5, arabic_text(worker),
                     ha='center', va='center', fontsize=10, fontweight='bold', rotation=0)

        ax1.set_xticks([])
        ax1.set_yticks([])
        ax1.spines['top'].set_visible(False)
        ax1.spines['right'].set_visible(False)
        ax1.spines['bottom'].set_visible(False)
        ax1.spines['left'].set_visible(False)

        title = f'جدول الدوريات - {month_name} {year}'
        ax1.set_title(arabic_text(title), fontsize=16, fontweight='bold', pad=15)

        # Legend
        legend_elements = [
            mpatches.Patch(facecolor=colors[0], label=arabic_text('C - دورية')),
            mpatches.Patch(facecolor=colors[1], label=arabic_text('A - صباحي')),
            mpatches.Patch(facecolor=colors[2], label=arabic_text('R - راحة'))
        ]
        ax1.legend(handles=legend_elements, loc='upper left', bbox_to_anchor=(0, -0.02),
                   ncol=3, frameon=False, fontsize=10)

        # Statistics
        stats_data = {worker: {'C': 0, 'A': 0, 'R': 0} for worker in worker_list}

        for day in range(size):
            for worker_idx, worker in enumerate(worker_list):
                shift = roster_type[roster[day][worker_idx]]
                stats_data[worker][shift] += 1

        workers_names = list(stats_data.keys())
        c_counts = [stats_data[w]['C'] for w in workers_names]
        a_counts = [stats_data[w]['A'] for w in workers_names]
        r_counts = [stats_data[w]['R'] for w in workers_names]

        x = np.arange(len(workers_names))
        width = 0.6

        bars1 = ax2.bar(x, c_counts, width, label=arabic_text('C - دورية'), color=colors[0])
        bars2 = ax2.bar(x, a_counts, width, bottom=c_counts, label=arabic_text('A - صباحي'), color=colors[1])
        bars3 = ax2.bar(x, r_counts, width, bottom=np.array(c_counts) + np.array(a_counts),
                        label=arabic_text('R - راحة'), color=colors[2])

        for i, (c, a, r) in enumerate(zip(c_counts, a_counts, r_counts)):
            if c > 0:
                ax2.text(i, c / 2, str(c), ha='center', va='center',
                         fontweight='bold', color='white', fontsize=9)
            if a > 0:
                ax2.text(i, c + a / 2, str(a), ha='center', va='center',
                         fontweight='bold', color='white', fontsize=9)
            if r > 0:
                ax2.text(i, c + a + r / 2, str(r), ha='center', va='center',
                         fontweight='bold', color='white', fontsize=9)

        ax2.set_ylabel(arabic_text('عدد الأيام'), fontsize=11, fontweight='bold')
        ax2.set_title(arabic_text('إحصائيات الشهر'), fontsize=12, fontweight='bold', pad=10)
        ax2.set_xticks(x)
        ax2.set_xticklabels([arabic_text(w) for w in workers_names], rotation=0, ha='center', fontsize=9)
        ax2.legend(loc='upper right', frameon=False)
        ax2.set_ylim(0, size + 2)
        ax2.grid(axis='y', alpha=0.3, linestyle='--')

        plt.tight_layout()

        # Add signature section at the bottom center with more space
        fig.text(0.5, 0.06, arabic_text('مشرف القسم/ مجدي عبد الرحيم'),
                 ha='center', va='top', fontsize=16, fontweight='bold')
        fig.text(0.5, 0.035, arabic_text(''),
                 ha='center', va='top', fontsize=14)

        # Add generous space at bottom for signature and white space
        plt.subplots_adjust(bottom=0.15)

        # Store figure for printing
        self.current_fig = fig

        # Embed in tkinter
        canvas = FigureCanvasTkAgg(fig, master=self.canvas_frame)
        canvas.draw()
        canvas.get_tk_widget().pack(side=tk.TOP, fill=tk.BOTH, expand=True)


if __name__ == "__main__":
    root = tk.Tk()
    app = RosterApp(root)
    root.mainloop()