from database import get_all_shift_entries, init_db, save_shift_entry
from flask import Flask, redirect, render_template, request, url_for

app = Flask(__name__)
init_db()


def calculate_pay(hourly_rate, gross_hours, unpaid_break_hours, shift_allowance=0.0):
  net_hours = gross_hours - unpaid_break_hours
  standard_limit = 40.0
  effective_rate = hourly_rate + shift_allowance

  if net_hours > standard_limit:
    regular_pay = standard_limit * effective_rate
    overtime_hours = net_hours - standard_limit
    overtime_pay = overtime_hours * (effective_rate * 1.5)
    total_pay = regular_pay + overtime_pay
  else:
    regular_pay = net_hours * effective_rate
    overtime_pay = 0.0
    total_pay = regular_pay

  return net_hours, regular_pay, overtime_pay, total_pay


@app.route("/", methods=["GET", "POST"])
def home():
  if request.method == "POST":
    hourly_rate = float(request.form["hourly_rate"])
    gross_hours = float(request.form["gross_hours"])
    unpaid_breaks = float(request.form["unpaid_breaks"])
    shift_allowance = float(request.form.get("shift_allowance") or 0.0)

    net_hrs, reg_pay, ot_pay, total_pay = calculate_pay(
        hourly_rate, gross_hours, unpaid_breaks, shift_allowance
    )

    save_shift_entry(
        hourly_rate,
        gross_hours,
        unpaid_breaks,
        shift_allowance,
        net_hrs,
        reg_pay,
        ot_pay,
        total_pay,
    )

    return redirect(url_for("home"))

  entries = get_all_shift_entries()
  latest_entry = entries[0] if entries else None

  return render_template(
      "index.html", latest_entry=latest_entry, entries=entries
  )


if __name__ == "__main__":
  app.run(debug=True, port=5050)