# ============================================================
# SMART INVENTORY FORECASTING SYSTEM
# PROFESSIONAL AI CHATBOT
# ============================================================

import os
import gradio as gr
import pandas as pd
import numpy as np

from groq import Groq
from sklearn.linear_model import LinearRegression


# ============================================================
# 1. GROQ API CONFIGURATION
# ============================================================

GROQ_API_KEY = os.environ.get("GROQ_API_KEY")

if GROQ_API_KEY:
    client = Groq(api_key=GROQ_API_KEY)
else:
    client = None


# ============================================================
# 2. FILE PATHS
# ============================================================

PRODUCT_FILE = "Database/products.csv"
SALES_FILE = "Database/sales.csv"
FORECAST_FILE = "Database/forecast.csv"


# ============================================================
# 3. LOAD PRODUCT DATA
# ============================================================

if os.path.exists(PRODUCT_FILE):

    products = pd.read_csv(PRODUCT_FILE)

else:

    products = pd.DataFrame(
        columns=[
            "Product_ID",
            "Product_Name",
            "Category",
            "Quantity",
            "Price"
        ]
    )


# ============================================================
# 4. LOAD SALES DATA
# ============================================================

if os.path.exists(SALES_FILE):

    sales = pd.read_csv(SALES_FILE)

else:

    sales = pd.DataFrame(
        columns=[
            "Sale_ID",
            "Product_ID",
            "Quantity_Sold",
            "Date"
        ]
    )


# ============================================================
# 5. CLEAN DATA
# ============================================================

if not products.empty:

    if "Quantity" in products.columns:
        products["Quantity"] = pd.to_numeric(
            products["Quantity"],
            errors="coerce"
        ).fillna(0)

    if "Price" in products.columns:
        products["Price"] = pd.to_numeric(
            products["Price"],
            errors="coerce"
        ).fillna(0)


if not sales.empty:

    if "Quantity_Sold" in sales.columns:
        sales["Quantity_Sold"] = pd.to_numeric(
            sales["Quantity_Sold"],
            errors="coerce"
        ).fillna(0)


# ============================================================
# 6. ML DEMAND PREDICTION
# ============================================================

def predict_product(product_id):

    if sales.empty:
        return 0

    if "Product_ID" not in sales.columns:
        return 0

    if "Quantity_Sold" not in sales.columns:
        return 0

    product_sales = sales[
        sales["Product_ID"].astype(str) == str(product_id)
    ].copy()

    if product_sales.empty:
        return 0

    quantities = product_sales["Quantity_Sold"].astype(float)

    # Only one record
    if len(quantities) == 1:
        return max(0, int(round(quantities.iloc[0])))

    try:

        X = np.arange(
            len(quantities)
        ).reshape(-1, 1)

        y = quantities.values

        model = LinearRegression()

        model.fit(X, y)

        next_index = np.array(
            [[len(quantities)]]
        )

        prediction = model.predict(
            next_index
        )[0]

        prediction = max(
            0,
            int(round(prediction))
        )

        return prediction

    except Exception:

        return max(
            0,
            int(round(quantities.mean()))
        )


# ============================================================
# 7. GENERATE ALL FORECASTS
# ============================================================

def get_forecast_text():

    if products.empty:
        return "No product data available."

    forecast_lines = []

    for _, product in products.iterrows():

        product_id = str(
            product.get("Product_ID", "")
        )

        product_name = str(
            product.get("Product_Name", product_id)
        )

        prediction = predict_product(
            product_id
        )

        forecast_lines.append(
            f"{product_name}: {prediction} units"
        )

    return "\n".join(forecast_lines)


# ============================================================
# 8. INVENTORY SUMMARY
# ============================================================

def get_inventory_summary():

    if products.empty:

        return "No inventory data available."

    total_products = len(products)

    total_stock = int(
        products["Quantity"].sum()
    )

    inventory_value = float(
        (
            products["Quantity"]
            * products["Price"]
        ).sum()
    )

    low_stock = len(
        products[
            products["Quantity"] <= 10
        ]
    )

    return f"""
Total Products: {total_products}

Total Stock: {total_stock} units

Inventory Value: ₹{inventory_value:,.2f}

Low Stock Products: {low_stock}
"""


# ============================================================
# 9. LOW STOCK REPORT
# ============================================================

def get_low_stock_report():

    if products.empty:
        return "No inventory data available."

    low_stock_products = products[
        products["Quantity"] <= 10
    ]

    if low_stock_products.empty:

        return "✅ No low-stock products found."

    result = []

    for _, product in low_stock_products.iterrows():

        result.append(
            f"⚠️ {product['Product_Name']} "
            f"({product['Product_ID']}) - "
            f"{int(product['Quantity'])} units remaining"
        )

    return "\n".join(result)


# ============================================================
# 10. SALES SUMMARY
# ============================================================

def get_sales_summary():

    if sales.empty:
        return "No sales data available."

    total_records = len(sales)

    total_units = int(
        sales["Quantity_Sold"].sum()
    )

    average_sales = float(
        sales["Quantity_Sold"].mean()
    )

    return f"""
Sales Records: {total_records}

Total Units Sold: {total_units}

Average Units per Sale: {average_sales:.2f}
"""


# ============================================================
# 11. REORDER RECOMMENDATIONS
# ============================================================

def get_reorder_report():

    if products.empty:
        return "No inventory data available."

    recommendations = []

    for _, product in products.iterrows():

        quantity = float(
            product["Quantity"]
        )

        product_id = str(
            product["Product_ID"]
        )

        product_name = str(
            product["Product_Name"]
        )

        predicted = predict_product(
            product_id
        )

        if quantity <= 10 or predicted > quantity:

            reorder_quantity = max(
                0,
                predicted * 2 - int(quantity)
            )

            recommendations.append(
                f"📦 {product_name}\n"
                f"   Current Stock: {int(quantity)} units\n"
                f"   Predicted Demand: {predicted} units\n"
                f"   Suggested Reorder: "
                f"{reorder_quantity} units"
            )

    if not recommendations:

        return "✅ Current inventory levels are healthy."

    return "\n\n".join(
        recommendations
    )


# ============================================================
# 12. PREPARE DATA FOR AI
# ============================================================

if not products.empty:

    product_data = products.to_string(
        index=False
    )

else:

    product_data = "No product data available."


if not sales.empty:

    sales_data = sales.tail(20).to_string(
        index=False
    )

else:

    sales_data = "No sales data available."


forecast_data = get_forecast_text()


# ============================================================
# 13. AI CHATBOT FUNCTION
# ============================================================

def chatbot(message, history=None):

    if not message or not message.strip():

        return "Please enter a question."


    # --------------------------------------------------------
    # API CHECK
    # --------------------------------------------------------

    if client is None:

        return """
⚠️ **Groq API Key Missing**

Please set your API key in PowerShell before running the application.

Example:

$env:GROQ_API_KEY="YOUR_GROQ_API_KEY"

Then restart the application.
"""


    # --------------------------------------------------------
    # SYSTEM PROMPT
    # --------------------------------------------------------

    system_prompt = f"""
You are Smart Inventory AI Assistant.

You are an intelligent business assistant for
a Smart Inventory Forecasting System.

Your responsibilities:

1. Inventory Analysis
2. Sales Analysis
3. Demand Forecasting
4. Low Stock Detection
5. Reorder Recommendations
6. Business Insights

IMPORTANT RULES:

- Use the provided data.
- Do not invent product information.
- Do not create random forecast values.
- Use the ML prediction values provided below.
- Give professional and easy-to-understand answers.
- Use headings and bullet points where useful.
- Mention numbers clearly.
- Keep answers concise but useful.
- If the user asks something unrelated to inventory,
  politely explain that you are an inventory assistant.

================ PRODUCT DATA ================

{product_data}


================ SALES DATA ================

{sales_data}


================ INVENTORY SUMMARY ================

{get_inventory_summary()}


================ LOW STOCK REPORT ================

{get_low_stock_report()}


================ SALES SUMMARY ================

{get_sales_summary()}


================ ML DEMAND FORECAST ================

{forecast_data}


================ REORDER RECOMMENDATIONS ================

{get_reorder_report()}

"""


    # --------------------------------------------------------
    # CONVERSATION HISTORY
    # --------------------------------------------------------

    messages = [
        {
            "role": "system",
            "content": system_prompt
        }
    ]


    if history:

        for item in history:

            if isinstance(item, dict):

                role = item.get("role")

                content = item.get("content")

                if role in ["user", "assistant"]:

                    if isinstance(content, str):

                        messages.append(
                            {
                                "role": role,
                                "content": content
                            }
                        )


    messages.append(
        {
            "role": "user",
            "content": message
        }
    )


    # --------------------------------------------------------
    # GROQ RESPONSE
    # --------------------------------------------------------

    try:

        response = client.chat.completions.create(

            model="llama-3.3-70b-versatile",

            messages=messages,

            temperature=0.2,

            max_tokens=600
        )


        answer = response.choices[
            0
        ].message.content

        return answer


    except Exception as error:

        print(
            "GROQ ERROR:",
            error
        )

        return f"""
⚠️ **AI Service Error**

Something went wrong while connecting
to the AI service.

Error:
`{str(error)}`
"""


# ============================================================
# 14. SEND MESSAGE FUNCTION
# ============================================================

def send_message(
    user_message,
    history
):

    history = history or []

    if not user_message or not user_message.strip():

        return history, ""


    try:

        answer = chatbot(
            user_message,
            history
        )


        history.append(
            {
                "role": "user",
                "content": user_message
            }
        )


        history.append(
            {
                "role": "assistant",
                "content": answer
            }
        )


        return history, ""


    except Exception as error:

        print(
            "SEND ERROR:",
            error
        )


        history.append(
            {
                "role": "user",
                "content": user_message
            }
        )


        history.append(
            {
                "role": "assistant",
                "content": f"⚠️ Error: {str(error)}"
            }
        )


        return history, ""


# ============================================================
# 15. QUICK QUESTION FUNCTION
# ============================================================

def quick_question(
    question,
    history
):

    history = history or []


    try:

        answer = chatbot(
            question,
            history
        )


        history.append(
            {
                "role": "user",
                "content": question
            }
        )


        history.append(
            {
                "role": "assistant",
                "content": answer
            }
        )


        return history


    except Exception as error:

        print(
            "QUICK QUESTION ERROR:",
            error
        )


        history.append(
            {
                "role": "user",
                "content": question
            }
        )


        history.append(
            {
                "role": "assistant",
                "content": f"⚠️ Error: {str(error)}"
            }
        )


        return history


# ============================================================
# 16. PROFESSIONAL CSS
# ============================================================

CSS = """

body {
    background: #f4f7ff !important;
}

.gradio-container {
    max-width: 1150px !important;
    margin: auto !important;
}

#main-card {
    background: linear-gradient(
        135deg,
        #ffffff,
        #f5f7ff
    );

    border-radius: 24px;
    padding: 25px;
    box-shadow:
        0 10px 35px rgba(55, 65, 81, 0.12);
}

#header {
    text-align: center;
    padding: 10px 0 20px 0;
}

.badge {
    display: inline-block;
    background: linear-gradient(
        135deg,
        #6366f1,
        #8b5cf6
    );

    color: white;
    padding: 8px 18px;
    border-radius: 30px;

    font-size: 13px;
    font-weight: 700;

    letter-spacing: 1px;

    margin-bottom: 10px;
}

.title {
    font-size: 34px;
    font-weight: 800;

    color: #172554;

    margin: 8px 0;
}

.subtitle {
    color: #64748b;
    font-size: 15px;
}

#chatbox {
    border-radius: 18px !important;
    border: 1px solid #e2e8f0 !important;
    box-shadow:
        0 5px 20px rgba(15, 23, 42, 0.06);
}

#question-box textarea {
    border-radius: 15px !important;
    border: 2px solid #e2e8f0 !important;
    font-size: 15px !important;
    padding: 15px !important;
}

#question-box textarea:focus {
    border-color: #6366f1 !important;
    box-shadow:
        0 0 0 3px rgba(99,102,241,0.12) !important;
}

#ask-button {
    background: linear-gradient(
        135deg,
        #6366f1,
        #7c3aed
    ) !important;

    color: white !important;

    border: none !important;

    border-radius: 14px !important;

    font-weight: 700 !important;

    font-size: 16px !important;
}

#clear-button {
    border-radius: 14px !important;
    font-weight: 700 !important;
}

.quick-title {
    font-size: 18px;
    font-weight: 800;
    color: #172554;
    margin: 15px 0 8px 0;
}

.quick-btn {
    border-radius: 13px !important;
    border: 1px solid #e2e8f0 !important;
    background: white !important;
    font-weight: 600 !important;
    color: #172554 !important;

    transition: all 0.2s ease !important;
}

.quick-btn:hover {
    border-color: #6366f1 !important;
    background: #eef2ff !important;
    transform: translateY(-2px);
}

.footer {
    text-align: center;
    color: #94a3b8;
    font-size: 13px;
    padding: 15px;
}

"""

# ============================================================
# 17. PROFESSIONAL UI
# ============================================================

with gr.Blocks(
    title="Smart Inventory AI",
) as demo:

    with gr.Column(
        elem_id="main-card"
    ):

        # ----------------------------------------------------
        # HEADER
        # ----------------------------------------------------

        gr.HTML(
            """
            <div id="header">

                <div class="badge">
                    ✨ AI POWERED INVENTORY MANAGEMENT
                </div>

                <div class="title">
                    🤖 Smart Inventory AI Assistant
                </div>

                <div class="subtitle">
                    Inventory Analysis • Sales Insights •
                    Demand Forecasting • Smart Recommendations
                </div>

            </div>
            """
        )


        # ----------------------------------------------------
        # CHATBOT
        # ----------------------------------------------------

        chatbot_ui = gr.Chatbot(
            label="Smart Inventory AI",
            height=470,
            elem_id="chatbox"
        )


        # ----------------------------------------------------
        # INPUT AREA
        # ----------------------------------------------------

        with gr.Row():

            message_box = gr.Textbox(
                placeholder=(
                    "Ask about inventory, sales, "
                    "forecast or recommendations..."
                ),
                show_label=False,
                lines=2,
                scale=5,
                elem_id="question-box"
            )


            ask_button = gr.Button(
                "🚀 Ask AI",
                variant="primary",
                scale=1,
                elem_id="ask-button"
            )


            clear_button = gr.Button(
                "🗑️ Clear",
                scale=1,
                elem_id="clear-button"
            )


        # ----------------------------------------------------
        # QUICK QUESTIONS
        # ----------------------------------------------------

        gr.HTML(
            """
            <div class="quick-title">
                💬 Quick Questions
            </div>
            """
        )


        with gr.Row():

            q1 = gr.Button(
                "📊 Inventory Summary",
                elem_classes="quick-btn"
            )

            q2 = gr.Button(
                "⚠️ Low Stock",
                elem_classes="quick-btn"
            )

            q3 = gr.Button(
                "🔮 Demand Forecast",
                elem_classes="quick-btn"
            )


        with gr.Row():

            q4 = gr.Button(
                "📈 Sales Analysis",
                elem_classes="quick-btn"
            )

            q5 = gr.Button(
                "📦 Reorder Products",
                elem_classes="quick-btn"
            )

            q6 = gr.Button(
                "💡 Recommendations",
                elem_classes="quick-btn"
            )


        # ----------------------------------------------------
        # FOOTER
        # ----------------------------------------------------

        gr.HTML(
            """
            <div class="footer">
                Smart Inventory Forecasting System
                &nbsp; • &nbsp;
                AI Powered
                &nbsp; • &nbsp;
                Built with Python + Gradio + Groq
            </div>
            """
        )


    # ========================================================
    # BUTTON EVENTS
    # ========================================================

    ask_button.click(
        fn=send_message,
        inputs=[
            message_box,
            chatbot_ui
        ],
        outputs=[
            chatbot_ui,
            message_box
        ]
    )


    # Enter key
    message_box.submit(
        fn=send_message,
        inputs=[
            message_box,
            chatbot_ui
        ],
        outputs=[
            chatbot_ui,
            message_box
        ]
    )


    # Clear
    clear_button.click(
        fn=lambda: [],
        inputs=None,
        outputs=chatbot_ui
    )


    # ========================================================
    # QUICK QUESTION EVENTS
    # ========================================================

    q1.click(
        fn=lambda history: quick_question(
            "Give me a complete inventory summary.",
            history
        ),
        inputs=chatbot_ui,
        outputs=chatbot_ui
    )


    q2.click(
        fn=lambda history: quick_question(
            "Show me all low stock products.",
            history
        ),
        inputs=chatbot_ui,
        outputs=chatbot_ui
    )


    q3.click(
        fn=lambda history: quick_question(
            "Give me the future demand forecast for all products.",
            history
        ),
        inputs=chatbot_ui,
        outputs=chatbot_ui
    )


    q4.click(
        fn=lambda history: quick_question(
            "Analyze my recent sales data.",
            history
        ),
        inputs=chatbot_ui,
        outputs=chatbot_ui
    )


    q5.click(
        fn=lambda history: quick_question(
            "Which products should be reordered?",
            history
        ),
        inputs=chatbot_ui,
        outputs=chatbot_ui
    )


    q6.click(
        fn=lambda history: quick_question(
            "Give me professional inventory recommendations.",
            history
        ),
        inputs=chatbot_ui,
        outputs=chatbot_ui
    )


# ============================================================
# 18. START APPLICATION
# ============================================================

if __name__ == "__main__":

    print("=" * 60)
    print("SMART INVENTORY AI ASSISTANT")
    print("=" * 60)

    print(
        f"Products Loaded: {len(products)}"
    )

    print(
        f"Sales Records: {len(sales)}"
    )

    if client:

        print("Groq API: Connected ✅")

    else:

        print("Groq API: Missing ⚠️")

    print("=" * 60)


    demo.launch(
        css=CSS,
        inbrowser=True
    )