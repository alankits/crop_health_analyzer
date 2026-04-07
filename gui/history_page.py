from __future__ import annotations

import tkinter as tk
from tkinter import messagebox, ttk

from config import theme
from database.repositories import AnalysisRepository
from gui.base_page import BasePage
from services.export_service import ExportService


class HistoryPage(BasePage):
    page_title = 'Analysis History'
    page_subtitle = 'Search, review, export, and delete previously saved analysis records.'

    def __init__(self, parent, controller):
        super().__init__(parent, controller)
        self.search_var = tk.StringVar()
        self.build_page_header()
        self._build_ui()

    def _build_ui(self):
        top = self.section_card(self, 'History Controls')
        top.pack(fill='x')
        controls = tk.Frame(top, bg=theme.CARD_BG)
        controls.pack(fill='x', padx=14, pady=(0, 14))

        tk.Label(controls, text='Search', bg=theme.CARD_BG, fg=theme.TEXT, font=theme.BODY_FONT).pack(side='left')
        tk.Entry(controls, textvariable=self.search_var, width=30, font=theme.BODY_FONT, relief='solid', bd=1).pack(side='left', padx=(6, 10), ipady=5)
        self.primary_button(controls, 'Refresh', self.refresh, bg=theme.PRIMARY_LIGHT, width=10).pack(side='left', padx=4)
        self.primary_button(controls, 'Delete Selected', self.delete_selected, bg=theme.DANGER, width=14).pack(side='left', padx=4)
        self.primary_button(controls, 'Export CSV', self.export_csv, width=10).pack(side='right', padx=4)
        self.primary_button(controls, 'Export PDF', self.export_pdf, bg=theme.INFO, width=10).pack(side='right', padx=4)

        table_card = self.section_card(self, 'Saved Records')
        table_card.pack(fill='both', expand=True, pady=(10, 0))

        table_frame = tk.Frame(table_card, bg=theme.CARD_BG)
        table_frame.pack(fill='both', expand=True, padx=14, pady=(0, 14))
        columns = ('ID', 'Crop', 'Image Path', 'Status', 'Score', 'Green %', 'Disease %', 'Edge %', 'Notes', 'Analyzed On')
        self.tree = ttk.Treeview(table_frame, columns=columns, show='headings', height=17)
        widths = [50, 110, 220, 110, 80, 80, 90, 80, 160, 150]
        for col, width in zip(columns, widths):
            self.tree.heading(col, text=col)
            self.tree.column(col, width=width, anchor='center')

        scrollbar = ttk.Scrollbar(table_frame, orient='vertical', command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)
        self.tree.pack(side='left', fill='both', expand=True)
        scrollbar.pack(side='right', fill='y')

    def on_show(self):
        self.refresh()

    def _records(self):
        return AnalysisRepository.get_all(self.search_var.get().strip())

    def refresh(self):
        records = self._records()
        for item in self.tree.get_children():
            self.tree.delete(item)
        for row in records:
            self.tree.insert('', 'end', values=(
                row['result_id'], row['crop_name'], row['image_path'], row['health_status'],
                row['health_score'], row['green_percentage'], row['disease_area_percentage'],
                row['edge_density'], row.get('notes', ''), str(row['analyzed_on'])[:19],
            ))
        self.controller.set_status(f'{len(records)} history record(s) loaded.')

    def delete_selected(self):
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning('Delete', 'Select a history row to delete.')
            return
        result_id = self.tree.item(selected[0])['values'][0]
        if messagebox.askyesno('Confirm Delete', 'Delete the selected analysis record?'):
            AnalysisRepository.delete(int(result_id))
            self.refresh()
            messagebox.showinfo('Deleted', 'Analysis record deleted successfully.')

    def export_csv(self):
        records = self._records()
        if not records:
            messagebox.showwarning('Export', 'No records available to export.')
            return
        path = ExportService.export_csv(records)
        self.controller.set_status(f'CSV exported to {path}')
        messagebox.showinfo('Export Complete', f'CSV exported successfully.\n\n{path}')

    def export_pdf(self):
        records = self._records()
        if not records:
            messagebox.showwarning('Export', 'No records available to export.')
            return
        path = ExportService.export_pdf(records)
        self.controller.set_status(f'PDF exported to {path}')
        messagebox.showinfo('Export Complete', f'PDF exported successfully.\n\n{path}')
