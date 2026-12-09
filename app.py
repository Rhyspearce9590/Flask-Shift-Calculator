from database import delete_shift_entry, get_all_shift_entries, init_db, save_shift_entry
from flask import Flask, flash, redirect, render_template, request, url_for

app = Flask(__name__)
app.secret_key = "dev-secret-key-change-in-production"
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


def validate_shift_inputs(hourly_rate, gross_hours, unpaid_breaks, shift_allowance):
  if hourly_rate < 0 or shift_allowance < 0:
    return "Hourly rate and shift allowance cannot be negative."
  if gross_hours <= 0:
    return "Gross clocked hours must be greater than zero."
  if unpaid_breaks < 0:
    return "Unpaid break hours cannot be negative."
  if unpaid_breaks > gross_hours:
    return "Unpaid break hours cannot exceed gross clocked hours."
  return None


@app.route("/", methods=["GET", "POST"])
def home():
  if request.method == "POST":
    try:
      hourly_rate = float(request.form["hourly_rate"])
      gross_hours = float(request.form["gross_hours"])
      unpaid_breaks = float(request.form["unpaid_breaks"])
      shift_allowance = float(request.form.get("shift_allowance") or 0.0)
    except (KeyError, ValueError):
      flash("Please enter valid numbers in all required fields.", "error")
      return redirect(url_for("home"))

    error = validate_shift_inputs(
        hourly_rate, gross_hours, unpaid_breaks, shift_allowance
    )
    if error:
      flash(error, "error")
      return redirect(url_for("home"))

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


@app.route("/delete/<int:entry_id>", methods=["POST"])
def delete_entry(entry_id):
  delete_shift_entry(entry_id)
  return redirect(url_for("home"))


if __name__ == "__main__":
  app.run(debug=True, port=5050)