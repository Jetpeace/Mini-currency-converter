
import os
import tkinter as tk
from tkinter import ttk, messagebox
from pathlib import Path

from PIL import Image, ImageTk
import requests
from dotenv import load_dotenv


# Load environment variables
BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR / ".env")

API_KEY = os.getenv("RAPIDAPI_KEY")

# Colors
cor0 = "#FFFFFF"  # White
cor1 = "#333333"  # Black
cor2 = "#EB5D51"  # Red
cor3 = "#0000FF"  # Blue
cor4 = "#EEC900"  # Gold


# Main window
window = tk.Tk()
window.geometry("300x320")
window.title("Currency Converter")
window.configure(bg=cor0)
window.resizable(height=False, width=False)


# Frames
top = tk.Frame(window, width=300, height=60, bg=cor3)
top.grid(row=0, column=0)

main = tk.Frame(window, width=300, height=260, bg=cor0)
main.grid(row=1, column=0)


# Currency symbols
symbols = {
    "USD": "$",
    "INR": "₹",
    "EUR": "€",
    "BRL": "R$",
    "CAD": "C$",
    "GBP": "£",
    "NGN": "₦"
}


# Conversion function
def convert():

    if not API_KEY:
        messagebox.showerror(
            "API Error",
            "API key not found. Please check your .env file."
        )
        return

    # Get user inputs
    currency_1 = combo1.get()
    currency_2 = combo2.get()
    amount = value.get().strip()

    # Validate currency selections
    if not currency_1 or not currency_2:
        messagebox.showwarning(
            "Missing Currency",
            "Please select both currencies."
        )
        return

    # Validate amount
    try:
        amount = float(amount)

        if amount <= 0:
            raise ValueError

    except ValueError:
        messagebox.showwarning(
            "Invalid Amount",
            "Please enter a valid amount greater than zero."
        )
        return

    # API URL
    url = "https://currency-converter18.p.rapidapi.com/api/v1/convert"

    # Request parameters
    querystring = {
        "from": currency_1,
        "to": currency_2,
        "amount": amount
    }

    # Request headers
    headers = {
        "x-rapidapi-host": "currency-converter18.p.rapidapi.com",
        "x-rapidapi-key": API_KEY
    }

    try:
        # Make API request
        response = requests.get(
            url,
            headers=headers,
            params=querystring,
            timeout=15
        )

        response.raise_for_status()

        # Parse response
        data = response.json()

        converted_amount = float(
            data["result"]["convertedAmount"]
        )

        # Format result
        symbol = symbols.get(currency_2, "")

        formatted = symbol + "{:,.2f}".format(converted_amount)

        # Display result
        result.config(text=formatted)

        print(converted_amount, formatted)

    except requests.exceptions.Timeout:
        messagebox.showerror(
            "Connection Error",
            "The API request timed out. Please try again."
        )

    except requests.exceptions.RequestException as error:
        messagebox.showerror(
            "API Error",
            f"Could not connect to the currency API.\n\n{error}"
        )

    except (KeyError, TypeError, ValueError):
        messagebox.showerror(
            "Conversion Error",
            "The API returned an unexpected response."
        )


# Top frame

icon_path = BASE_DIR / "icon.png"

try:
    app_icon = Image.open(icon_path)
    app_icon = app_icon.resize((40, 40))
    icon = ImageTk.PhotoImage(app_icon)

    app_name = tk.Label(
        top,
        image=icon,
        compound=tk.LEFT,
        text="Currency Converter",
        height=5,
        padx=13,
        pady=30,
        anchor=tk.CENTER,
        font=("Arial", 16, "bold"),
        bg=cor3,
        fg=cor0
    )

except FileNotFoundError:
    app_name = tk.Label(
        top,
        text="Currency Converter",
        height=5,
        padx=13,
        pady=30,
        anchor=tk.CENTER,
        font=("Arial", 16, "bold"),
        bg=cor3,
        fg=cor0
    )

app_name.place(x=0, y=0)


# Main frame

result = tk.Label(
    main,
    text=" ",
    width=16,
    height=2,
    pady=7,
    relief="solid",
    anchor=tk.CENTER,
    font=("Ivy", 15, "bold"),
    bg=cor0,
    fg=cor1
)

result.place(x=50, y=10)


# Available currencies

currency = ["CAD", "BRL", "EUR", "INR", "USD", "GBP", "NGN"]


# From currency

from_label = tk.Label(
    main,
    text="From",
    width=8,
    height=1,
    pady=0,
    padx=0,
    relief="flat",
    anchor=tk.NW,
    font=("Ivy", 10, "bold"),
    bg=cor0,
    fg=cor1
)

from_label.place(x=48, y=90)

combo1 = ttk.Combobox(
    main,
    width=8,
    justify=tk.CENTER,
    font=("Ivy", 12, "bold"),
    state="readonly"
)

combo1["values"] = currency
combo1.place(x=50, y=115)


# To currency

to_label = tk.Label(
    main,
    text="To",
    width=8,
    height=1,
    pady=0,
    padx=0,
    relief="flat",
    anchor=tk.NW,
    font=("Ivy", 10, "bold"),
    bg=cor0,
    fg=cor1
)

to_label.place(x=158, y=90)

combo2 = ttk.Combobox(
    main,
    width=8,
    justify=tk.CENTER,
    font=("Ivy", 12, "bold"),
    state="readonly"
)

combo2["values"] = currency
combo2.place(x=160, y=115)


# Amount entry

value = tk.Entry(
    main,
    width=22,
    justify=tk.CENTER,
    font=("Ivy", 12, "bold"),
    relief=tk.SOLID
)

value.place(x=50, y=155)


# Convert button

button = tk.Button(
    main,
    text="Convert",
    width=19,
    padx=5,
    height=1,
    bg=cor3,
    fg=cor0,
    font=("Ivy", 12, "bold"),
    command=convert
)

button.place(x=50, y=210)


# Start application

window.mainloop()
