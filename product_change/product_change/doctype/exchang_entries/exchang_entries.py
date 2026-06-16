# Copyright (c) 2026, prasanth and contributors
# For license information, please see license.txt

# import frappe
# from frappe.model.document import Document


# class ExchangEntries(Document):
# 	pass


# import frappe
# from frappe.model.document import Document


# class ExchangeEntry(Document):

#     def validate(self):
#         self.validate_stock()

#     def on_submit(self):
#         self.create_stock_entry()

#     def validate_stock(self):

#         for row in self.items:

#             if not row.new_item:
#                 continue

#             available_qty = frappe.db.get_value(
#                 "Bin",
#                 {
#                     "item_code": row.new_item,
#                     "warehouse": self.warehouse
#                 },
#                 "actual_qty"
#             ) or 0

#             if available_qty < row.exchange_qty:
#                 frappe.throw(
#                     f"Insufficient Stock for Item {row.new_item}. Available Qty: {available_qty}"
#                 )

#     def create_stock_entry(self):

#         stock_entry = frappe.new_doc("Stock Entry")
#         stock_entry.stock_entry_type = "Material Transfer"

#         for row in self.items:

#             # Returned Item Back To Stock
#             stock_entry.append(
#                 "items",
#                 {
#                     "item_code": row.original_item,
#                     "t_warehouse": self.warehouse,
#                     "qty": row.return_qty
#                 }
#             )

#             # New Item Out From Stock
#             stock_entry.append(
#                 "items",
#                 {
#                     "item_code": row.new_item,
#                     "s_warehouse": self.warehouse,
#                     "qty": row.exchange_qty
#                 }
#             )

#         stock_entry.insert(ignore_permissions=True)
#         stock_entry.submit()

#         self.db_set("stock_entry", stock_entry.name)


# @frappe.whitelist()
# def get_invoice_items(sales_invoice):

#     invoice = frappe.get_doc(
#         "Sales Invoice",
#         sales_invoice
#     )

#     data = []

#     for row in invoice.items:

#         data.append(
#             {
#                 "item_code": row.item_code,
#                 "qty": row.qty,
#                 "rate": row.rate
#             }
#         )

#     return data




# import frappe
# from frappe.model.document import Document


# class ExchangEntries(Document):

#     def validate(self):
#         self.validate_stock()

#     def on_submit(self):
#         self.create_stock_entry()

#     def validate_stock(self):

#         for row in self.items:

#             if not row.new_item:
#                 continue

#             available_qty = frappe.db.get_value(
#                 "Bin",
#                 {
#                     "item_code": row.new_item,
#                     "warehouse": self.warehouse
#                 },
#                 "actual_qty"
#             ) or 0

#             if available_qty < row.exchange_qty:
#                 frappe.throw(
#                     f"Insufficient Stock for Item {row.new_item}. Available Qty: {available_qty}"
#                 )

#     def create_stock_entry(self):

#         stock_entry = frappe.new_doc("Stock Entry")
#         stock_entry.stock_entry_type = "Material Transfer"

#         for row in self.items:

#             # Returned Item Back To Stock
#             stock_entry.append(
#                 "items",
#                 {
#                     "item_code": row.original_item,
#                     "t_warehouse": self.warehouse,
#                     "qty": row.return_qty
#                 }
#             )

#             # New Item Issue
#             stock_entry.append(
#                 "items",
#                 {
#                     "item_code": row.new_item,
#                     "s_warehouse": self.warehouse,
#                     "qty": row.exchange_qty
#                 }
#             )

#         stock_entry.insert(ignore_permissions=True)
#         stock_entry.submit()

#         self.db_set("stock_entry", stock_entry.name)


# @frappe.whitelist()
# def get_invoice_items(sales_invoice):

#     invoice = frappe.get_doc("Sales Invoice", sales_invoice)

#     data = []

#     for row in invoice.items:
#         data.append({
#             "item_code": row.item_code,
#             "qty": row.qty,
#             "rate": row.rate
#         })

#     return data
import frappe
from frappe.model.document import Document


class ExchangEntries(Document):

    def validate(self):
        self.validate_stock()

    def on_submit(self):
        self.create_stock_entry()

    def validate_stock(self):

        for row in self.exchange_entry_item:

            if not row.new_item:
                frappe.throw("Please Select New Item")

            if not row.exchange_qty:
                frappe.throw("Please Enter Exchange Qty")

            available_qty = frappe.db.get_value(
                "Bin",
                {
                    "item_code": row.new_item,
                    "warehouse": self.warehouse
                },
                "actual_qty"
            ) or 0

            if available_qty < row.exchange_qty:
                frappe.throw(
                    f"Insufficient Stock for Item {row.new_item}. Available Qty: {available_qty}"
                )

    def create_stock_entry(self):

        # Returned Item Receipt
        receipt = frappe.new_doc("Stock Entry")
        receipt.stock_entry_type = "Material Receipt"
        receipt.company = self.company

        for row in self.exchange_entry_item:

            receipt.append(
                "items",
                {
                    "item_code": row.original_item,
                    "qty": row.return_qty,
                    "t_warehouse": self.warehouse
                }
            )

        receipt.insert(ignore_permissions=True)
        receipt.submit()

        # New Item Issue
        issue = frappe.new_doc("Stock Entry")
        issue.stock_entry_type = "Material Issue"
        issue.company = self.company

        for row in self.exchange_entry_item:

            issue.append(
                "items",
                {
                    "item_code": row.new_item,
                    "qty": row.exchange_qty,
                    "s_warehouse": self.warehouse
                }
            )

        issue.insert(ignore_permissions=True)
        issue.submit()

        self.db_set("stock_entry", issue.name)


@frappe.whitelist()
def get_invoice_items(sales_invoice):

    invoice = frappe.get_doc("Sales Invoice", sales_invoice)

    data = []

    for row in invoice.items:
        data.append(
            {
                "item_code": row.item_code,
                "qty": row.qty,
                "rate": row.rate
            }
        )
        
        return data