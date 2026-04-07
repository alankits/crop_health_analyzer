from __future__ import annotations

import tkinter as tk
from tkinter import ttk

from config import theme
from core.helpers import truncate
from gui.base_page import BasePage
from services.dashboard_service import DashboardService


class DashboardPage(BasePage):
    page_title = 'Dashboard'
    page_subtitle = 'Monitor crop analyses, average health score, and recent uploads.'

    def __init__(self, parent, controller):
        super().__init__(parent, controller)
        self.summary_labels = {}
        self.build_page_header()
        self._build_ui()

    def _build_ui(self):
        card_row = tk.Frame(self, bg=theme.BG_APP)
        card_row.pack(fill='x', pady=(0, 10))
        cards = [
            ('Total Analyses', 'total_analyses'),
            ('Average Health Score', 'avg_health_score'),
            ('Crop Types', 'total_crops'),
            ('Farmers Registered', 'total_farmers'),
            ('Healthy Plants', 'healthy_count'),
        ]
        for title, key in cards:
            card = self.section_card(card_row)
            card.pack(side='left', fill='both', expand=True, padx=(0, 10) if key != 'healthy_count' else 0)
            inner = tk.Frame(card, bg=theme.CARD_SOFT)
            inner.pack(fill='both', expand=True, padx=12, pady=12)
            tk.Label(inner, text=title, bg=theme.CARD_SOFT, fg=theme.MUTED, font=theme.CARD_TITLE_FONT).pack(anchor='w')
            label = tk.Label(inner, text='0', bg=theme.CARD_SOFT, fg=theme.TEXT, font=theme.CARD_VALUE_FONT)
            label.pack(anchor='w', pady=(8, 0))
            self.summary_labels[key] = label

        middle = tk.Frame(self, bg=theme.BG_APP)
        middle.pack(fill='both', expand=True)

        left = self.section_card(middle, 'Status Distribution')
        left.pack(side='left', fill='both', expand=True, padx=(0, 10))
        self.status_canvas = tk.Canvas(left, bg='white', highlightthickness=0, height=290)
        self.status_canvas.pack(fill='both', expand=True, padx=14, pady=(0, 14))

        right = self.section_card(middle, 'Analyses Per Crop')
        right.pack(side='left', fill='both', expand=True)
        self.crop_canvas = tk.Canvas(right, bg='white', highlightthickness=0, height=290)
        self.crop_canvas.pack(fill='both', expand=True, padx=14, pady=(0, 14))

        bottom = self.section_card(self, 'Recent Uploads')
        bottom.pack(fill='both', expand=False, pady=(10, 0))
        cols = ('Crop', 'Status', 'Score', 'Analyzed On')
        self.tree = ttk.Treeview(bottom, columns=cols, show='headings', height=6)
        for col, width in zip(cols, [180, 140, 120, 180]):
            self.tree.heading(col, text=col)
            self.tree.column(col, width=width, anchor='center')
        self.tree.pack(fill='x', padx=14, pady=(0, 14))

    def on_show(self):
        self.refresh()

    def refresh(self):
        summary = DashboardService.get_summary()
        self.summary_labels['total_analyses'].config(text=str(summary.get('total_analyses', 0)))
        self.summary_labels['avg_health_score'].config(text=f"{summary.get('avg_health_score', 0):.2f}")
        self.summary_labels['total_crops'].config(text=str(summary.get('total_crops', 0)))
        self.summary_labels['total_farmers'].config(text=str(summary.get('total_farmers', 0)))
        self.summary_labels['healthy_count'].config(text=str(summary.get('healthy_count', 0) or 0))

        self._draw_bar_chart(self.status_canvas, DashboardService.get_status_distribution(), {
            'Healthy': theme.SUCCESS,
            'Mild Stress': theme.WARNING,
            'Diseased': theme.DANGER,
        }, '#7a8e83')
        self._draw_bar_chart(self.crop_canvas, DashboardService.get_crop_distribution(), {}, theme.PRIMARY_LIGHT)

        for row in self.tree.get_children():
            self.tree.delete(row)
        for item in DashboardService.get_recent_uploads():
            self.tree.insert('', 'end', values=(item['crop_name'], item['health_status'], item['health_score'], str(item['analyzed_on'])[:19]))

    def _draw_bar_chart(self, canvas: tk.Canvas, data: dict, palette: dict, default_color: str):
        canvas.delete('all')
        canvas.update_idletasks()
        width = max(canvas.winfo_width(), 360)
        height = max(canvas.winfo_height(), 280)
        if not data:
            canvas.create_text(width / 2, height / 2, text='No data available yet.\nRun an analysis to populate the dashboard.', fill=theme.MUTED, font=theme.BODY_FONT)
            return

        pad_left, pad_right, pad_top, pad_bottom = 40, 10, 20, 56
        chart_width = width - pad_left - pad_right
        chart_height = height - pad_top - pad_bottom
        items = list(data.items())
        max_val = max(v for _, v in items) or 1
        bar_width = max(38, min(60, chart_width // max(len(items), 1) - 14))
        spacing = max(12, (chart_width - (bar_width * len(items))) // (len(items) + 1))

        canvas.create_line(pad_left, pad_top, pad_left, pad_top + chart_height, fill='#cfd9d2')
        canvas.create_line(pad_left, pad_top + chart_height, pad_left + chart_width, pad_top + chart_height, fill='#cfd9d2')

        for i, val in enumerate([0, max_val // 2, max_val]):
            y = pad_top + chart_height - (0 if max_val == 0 else (val / max_val) * chart_height)
            canvas.create_text(pad_left - 6, y, text=str(int(val)), anchor='e', fill=theme.MUTED, font=theme.SMALL_FONT)

        for idx, (label, value) in enumerate(items):
            x1 = pad_left + spacing + idx * (bar_width + spacing)
            x2 = x1 + bar_width
            bar_height = 0 if max_val == 0 else (value / max_val) * chart_height
            y1 = pad_top + chart_height - bar_height
            y2 = pad_top + chart_height
            color = palette.get(label, default_color)
            canvas.create_rectangle(x1, y1, x2, y2, fill=color, outline='')
            canvas.create_text((x1 + x2) / 2, y1 - 8, text=str(value), fill=theme.TEXT, font=(theme.FONT_FAMILY, 9, 'bold'))
            canvas.create_text((x1 + x2) / 2, y2 + 16, text=truncate(label, 12), fill=theme.MUTED, font=theme.SMALL_FONT)
