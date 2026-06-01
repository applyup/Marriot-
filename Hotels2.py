import streamlit as st
from datetime import date
import csv
import os

from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle
)

from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet

# -----------------------------
# PAGE CONFIG
# -----------------------------

st.set_page_config(
    page_title="Marriot Hotel",
    layout="centered"
)

# -----------------------------
# SESSION STATE
# -----------------------------

if "login" not in st.session_state:
    st.session_state.login = False

# -----------------------------
# TITLE
# -----------------------------

st.title("🏨 Marriot Hotel Booking System")

# -----------------------------
# LOGIN SECTION
# -----------------------------

if st.session_state.login == False:

    st.subheader("🔐 Customer Login")

    customer_name = st.text_input(
        "Enter Your Name"
    )

    customer_email = st.text_input(
        "Enter Your Email"
    )

    if st.button("Login"):

        if customer_name and customer_email:

            st.session_state.login = True

            st.session_state.customer_name = customer_name

            st.session_state.customer_email = customer_email

            st.success(
                "✅ Login Successful"
            )

        else:

            st.error(
                "Please Enter Name and Email"
            )

# -----------------------------
# AFTER LOGIN
# -----------------------------

if st.session_state.login == True:

    st.subheader(
        f"Welcome {st.session_state.customer_name} 👋"
    )

    # -----------------------------
    # DATE SECTION
    # -----------------------------

    st.subheader("📅 Select Stay Dates")

    checkin_date = st.date_input(
        "Check-In Date",
        value=date.today()
    )

    checkout_date = st.date_input(
        "Check-Out Date",
        value=date.today()
    )

    # -----------------------------
    # ROOM SELECTION
    # -----------------------------

    st.subheader("🏨 Select Room Type")

    room_type = st.selectbox(
        "Choose Your Room",
        [
            "Deluxe Room",
            "Luxury Suite"
        ]
    )

    # -----------------------------
    # ROOM PRICE
    # -----------------------------

    if room_type == "Deluxe Room":

        room_price = 5000

    else:

        room_price = 12000

    # -----------------------------
    # OPTIONAL SERVICES
    # -----------------------------

    st.subheader("🍽️ Optional Services")

    breakfast = st.checkbox(
        "Breakfast Included (₹1000/day)"
    )

    others = st.checkbox(
        "Extra Facilities (₹2000)"
    )

    # -----------------------------
    # CONFIRM BOOKING
    # -----------------------------

    if st.button("Confirm Booking"):

        if checkout_date > checkin_date:

            # -----------------------------
            # CALCULATIONS
            # -----------------------------

            total_days = (
                checkout_date - checkin_date
            ).days

            room_cost = (
                room_price * total_days
            )

            breakfast_cost = 0

            if breakfast:

                breakfast_cost = (
                    1000 * total_days
                )

            facilities_cost = 0

            if others:

                facilities_cost = 2000

            subtotal = (
                room_cost +
                breakfast_cost +
                facilities_cost
            )

            gst = subtotal * 0.18

            final_total = subtotal + gst

            # -----------------------------
            # SAVE CSV HISTORY
            # -----------------------------

            csv_file = "booking_history.csv"

            file_exists = os.path.isfile(
                csv_file
            )

            with open(
                csv_file,
                mode="a",
                newline=""
            ) as file:

                writer = csv.writer(file)

                if not file_exists:

                    writer.writerow([
                        "Customer Name",
                        "Email",
                        "Room Type",
                        "Check-In",
                        "Check-Out",
                        "Days",
                        "Breakfast",
                        "Facilities",
                        "Final Total"
                    ])

                writer.writerow([
                    st.session_state.customer_name,
                    st.session_state.customer_email,
                    room_type,
                    checkin_date,
                    checkout_date,
                    total_days,
                    breakfast,
                    others,
                    final_total
                ])

            # -----------------------------
            # SUCCESS MESSAGE
            # -----------------------------

            st.success(
                "✅ Your Booking Has Been Confirmed"
            )

            # -----------------------------
            # STYLISH INVOICE BOX
            # -----------------------------

            st.markdown("""
            <style>

            .invoice-box{
                background-color:#f5f5f5;
                padding:25px;
                border-radius:15px;
                border:2px solid #dcdcdc;
                box-shadow:2px 2px 15px rgba(0,0,0,0.1);
                margin-top:20px;
            }

            .invoice-title{
                font-size:30px;
                font-weight:bold;
                color:#2E86C1;
                text-align:center;
                margin-bottom:20px;
            }

            .invoice-text{
                font-size:18px;
                margin-bottom:10px;
            }

            .total-amount{
                font-size:28px;
                font-weight:bold;
                color:green;
                text-align:center;
                margin-top:20px;
            }

            </style>
            """, unsafe_allow_html=True)

            st.markdown(f"""

            <div class="invoice-box">

            <div class="invoice-title">
            🧾 HOTEL BOOKING INVOICE
            </div>

            <div class="invoice-text">
            <b>👤 Customer:</b>
            {st.session_state.customer_name}
            </div>

            <div class="invoice-text">
            <b>📧 Email:</b>
            {st.session_state.customer_email}
            </div>

            <div class="invoice-text">
            <b>🏨 Room Type:</b>
            {room_type}
            </div>

            <div class="invoice-text">
            <b>📅 Check-In:</b>
            {checkin_date}
            </div>

            <div class="invoice-text">
            <b>📅 Check-Out:</b>
            {checkout_date}
            </div>

            <div class="invoice-text">
            <b>🛏️ Total Stay:</b>
            {total_days} Days
            </div>

            <hr>

            <div class="invoice-text">
            <b>💰 Room Charges:</b>
            ₹{room_cost}
            </div>

            <div class="invoice-text">
            <b>🍽️ Breakfast Charges:</b>
            ₹{breakfast_cost}
            </div>

            <div class="invoice-text">
            <b>✨ Extra Facilities:</b>
            ₹{facilities_cost}
            </div>

            <div class="invoice-text">
            <b>🧾 GST (18%):</b>
            ₹{gst:.2f}
            </div>

            <div class="total-amount">
            💵 Final Total:
            ₹{final_total:.2f}
            </div>

            </div>

            """, unsafe_allow_html=True)

            # -----------------------------
            # GENERATE PDF
            # -----------------------------

            file_path = "Hotel_Invoice.pdf"

            doc = SimpleDocTemplate(
                file_path
            )

            styles = getSampleStyleSheet()

            content = []

            content.append(
                Paragraph(
                    "HOTEL INVOICE",
                    styles["Title"]
                )
            )

            content.append(
                Spacer(1, 20)
            )

            details = [
                f"Customer Name: {st.session_state.customer_name}",
                f"Email: {st.session_state.customer_email}",
                f"Room Type: {room_type}",
                f"Check-In Date: {checkin_date}",
                f"Check-Out Date: {checkout_date}",
                f"Total Stay: {total_days} Days"
            ]

            for detail in details:

                content.append(
                    Paragraph(
                        detail,
                        styles["Normal"]
                    )
                )

            content.append(
                Spacer(1, 20)
            )

            invoice_data = [
                ["Description", "Amount"],
                ["Room Charges", str(room_cost)],
                ["Breakfast", str(breakfast_cost)],
                ["Facilities", str(facilities_cost)],
                ["GST (18%)", f"{gst:.2f}"],
                ["Final Total", f"{final_total:.2f}"]
            ]

            table = Table(
                invoice_data
            )

            table.setStyle(
                TableStyle([
                    (
                        "GRID",
                        (0, 0),
                        (-1, -1),
                        1,
                        colors.black
                    ),

                    (
                        "BACKGROUND",
                        (0, 0),
                        (-1, 0),
                        colors.grey
                    ),

                    (
                        "TEXTCOLOR",
                        (0, 0),
                        (-1, 0),
                        colors.white
                    ),
                ])
            )

            content.append(table)

            content.append(
                Spacer(1, 20)
            )

            content.append(
                Paragraph(
                    "Thank You For Staying With Us!",
                    styles["Normal"]
                )
            )

            doc.build(content)

            # -----------------------------
            # DOWNLOAD BUTTON
            # -----------------------------

            with open(
                file_path,
                "rb"
            ) as pdf_file:

                st.download_button(
                    label="📥 Download Invoice",
                    data=pdf_file,
                    file_name="Hotel_Invoice.pdf",
                    mime="application/pdf"
                )

        else:

            st.error(
                "❌ Check-Out must be after Check-In"
            )
