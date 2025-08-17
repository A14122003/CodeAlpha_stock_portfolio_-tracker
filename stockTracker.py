import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import csv

# Hardcoded stock prices (dummy data)
STOCK_PRICES = {
    "AAPL": 180,
    "TSLA": 250,
    "MSFT": 310,
    "GOOGL": 135,
    "AMZN": 140,
    "META": 290
}

class StockPortfolioTracker:
    def __init__(self, root):
        self.root = root
        self.root.title("📊 Stock Portfolio Tracker")
        self.root.geometry("700x500")
        self.root.config(bg="#2c3e50")

        # Portfolio storage
        self.portfolio = []

        # Title
        title_label = tk.Label(root, text="Stock Portfolio Tracker", 
                               font=("Helvetica", 22, "bold"), 
                               bg="#2c3e50", fg="#f1c40f")
        title_label.pack(pady=10)

        # Input frame
        input_frame = tk.Frame(root, bg="#34495e", padx=20, pady=15)
        input_frame.pack(pady=10)

        tk.Label(input_frame, text="Stock Symbol:", font=("Helvetica", 14), 
                 bg="#34495e", fg="white").grid(row=0, column=0, padx=10, pady=5, sticky="w")
        self.stock_entry = ttk.Combobox(input_frame, values=list(STOCK_PRICES.keys()), font=("Helvetica", 14))
        self.stock_entry.grid(row=0, column=1, padx=10, pady=5)

        tk.Label(input_frame, text="Quantity:", font=("Helvetica", 14), 
                 bg="#34495e", fg="white").grid(row=1, column=0, padx=10, pady=5, sticky="w")
        self.qty_entry = tk.Entry(input_frame, font=("Helvetica", 14))
        self.qty_entry.grid(row=1, column=1, padx=10, pady=5)

        add_button = tk.Button(input_frame, text="➕ Add Stock", font=("Helvetica", 14, "bold"), 
                               bg="#27ae60", fg="white", command=self.add_stock)
        add_button.grid(row=2, column=0, columnspan=2, pady=10)

        # Portfolio Treeview
        self.tree = ttk.Treeview(root, columns=("Symbol", "Quantity", "Price", "Total"), show="headings", height=8)
        self.tree.heading("Symbol", text="Stock Symbol")
        self.tree.heading("Quantity", text="Quantity")
        self.tree.heading("Price", text="Price ($)")
        self.tree.heading("Total", text="Total Value ($)")
        self.tree.pack(pady=10, fill="x")

        style = ttk.Style()
        style.configure("Treeview.Heading", font=("Helvetica", 12, "bold"))
        style.configure("Treeview", rowheight=28, font=("Helvetica", 11))

        # Total Value Label
        self.total_label = tk.Label(root, text="Total Investment: $0", 
                                    font=("Helvetica", 16, "bold"), 
                                    bg="#2c3e50", fg="#e74c3c")
        self.total_label.pack(pady=10)

        # Button Frame
        btn_frame = tk.Frame(root, bg="#2c3e50")
        btn_frame.pack(pady=10)

        save_button = tk.Button(btn_frame, text="💾 Export to CSV", font=("Helvetica", 14, "bold"), 
                                bg="#2980b9", fg="white", command=self.save_csv)
        save_button.grid(row=0, column=0, padx=10)

        clear_button = tk.Button(btn_frame, text="🔄 Clear Portfolio", font=("Helvetica", 14, "bold"), 
                                 bg="#c0392b", fg="white", command=self.clear_portfolio)
        clear_button.grid(row=0, column=1, padx=10)

    def add_stock(self):
        stock = self.stock_entry.get().upper()
        qty = self.qty_entry.get()

        if not stock or not qty.isdigit():
            messagebox.showerror("Error", "Enter valid stock symbol and quantity.")
            return

        qty = int(qty)
        if stock not in STOCK_PRICES:
            messagebox.showerror("Error", f"Stock {stock} not available.")
            return

        price = STOCK_PRICES[stock]
        total = price * qty
        self.portfolio.append((stock, qty, price, total))

        self.tree.insert("", tk.END, values=(stock, qty, price, total))
        self.update_total()

        self.stock_entry.set("")
        self.qty_entry.delete(0, tk.END)

    def update_total(self):
        total_investment = sum(item[3] for item in self.portfolio)
        self.total_label.config(text=f"Total Investment: ${total_investment}")

    def save_csv(self):
        if not self.portfolio:
            messagebox.showwarning("Warning", "Portfolio is empty!")
            return
        file_path = filedialog.asksaveasfilename(defaultextension=".csv", 
                                                 filetypes=[("CSV files", "*.csv")])
        if file_path:
            with open(file_path, mode="w", newline="") as file:
                writer = csv.writer(file)
                writer.writerow(["Stock Symbol", "Quantity", "Price", "Total Value"])
                writer.writerows(self.portfolio)
            messagebox.showinfo("Success", f"Portfolio saved to {file_path}")

    def clear_portfolio(self):
        self.portfolio.clear()
        for item in self.tree.get_children():
            self.tree.delete(item)
        self.update_total()


if __name__ == "__main__":
    root = tk.Tk()
    app = StockPortfolioTracker(root)
    root.mainloop()
