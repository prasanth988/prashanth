import frappe
from frappe import _


def execute(filters=None):

    columns = get_columns()

    data = get_data(filters)

    total_debit = sum(d.get("debit", 0) for d in data)
    total_credit = sum(d.get("credit", 0) for d in data)

    report_summary = [
        {
            "label": _("Total Debit"),
            "value": total_debit,
            "indicator": "Green",
            "datatype": "Currency",
        },
        {
            "label": _("Total Credit"),
            "value": total_credit,
            "indicator": "Blue",
            "datatype": "Currency",
        },
        {
            "label": _("Net Balance"),
            "value": total_debit - total_credit,
            "indicator": "Orange",
            "datatype": "Currency",
        }
    ]

    return columns, data, None, None, report_summary


def get_columns():

    return [

        {
            "label": _("Posting Date"),
            "fieldname": "posting_date",
            "fieldtype": "Date",
            "width": 120
        },

        {
            "label": _("Account"),
            "fieldname": "account",
            "fieldtype": "Link",
            "options": "Account",
            "width": 250
        },

        {
            "label": _("Voucher Type"),
            "fieldname": "voucher_type",
            "fieldtype": "Data",
            "width": 140
        },

        {
            "label": _("Voucher No"),
            "fieldname": "voucher_no",
            "fieldtype": "Dynamic Link",
            "options": "voucher_type",
            "width": 180
        },

        {
            "label": _("Party Type"),
            "fieldname": "party_type",
            "fieldtype": "Data",
            "width": 120
        },

        {
            "label": _("Party"),
            "fieldname": "party",
            "fieldtype": "Data",
            "width": 180
        },

        {
            "label": _("Cost Center"),
            "fieldname": "cost_center",
            "fieldtype": "Link",
            "options": "Cost Center",
            "width": 180
        },

        {
            "label": _("Project"),
            "fieldname": "project",
            "fieldtype": "Link",
            "options": "Project",
            "width": 180
        },

        {
            "label": _("Debit"),
            "fieldname": "debit",
            "fieldtype": "Currency",
            "width": 140
        },

        {
            "label": _("Credit"),
            "fieldname": "credit",
            "fieldtype": "Currency",
            "width": 140
        }

    ]


def get_conditions(filters):

    conditions = ""

    if filters.get("company"):
        conditions += " AND company=%(company)s"

    if filters.get("finance_book"):
        conditions += " AND finance_book=%(finance_book)s"

    if filters.get("cost_center"):
        conditions += " AND cost_center=%(cost_center)s"

    if filters.get("project"):
        conditions += " AND project=%(project)s"

    if filters.get("voucher_type"):
        conditions += " AND voucher_type=%(voucher_type)s"

    if filters.get("party_type"):
        conditions += " AND party_type=%(party_type)s"

    if filters.get("party"):
        conditions += " AND party=%(party)s"

    if filters.get("from_date"):
        conditions += " AND posting_date >= %(from_date)s"

    if filters.get("to_date"):
        conditions += " AND posting_date <= %(to_date)s"

    return conditions


def get_group_by(filters):

    group_by = ""

    if filters.get("group_by") == "Voucher":
        group_by = "voucher_no"

    elif filters.get("group_by") == "Account":
        group_by = "account"

    elif filters.get("group_by") == "Party":
        group_by = "party"

    elif filters.get("group_by") == "Cost Center":
        group_by = "cost_center"

    return group_by


def get_data(filters):

    conditions = get_conditions(filters)

    group_by = get_group_by(filters)

    if group_by:

        query = f"""
            SELECT
                {group_by} as grouping_field,
                SUM(debit) as debit,
                SUM(credit) as credit
            FROM `tabGL Entry`
            WHERE docstatus < 2
            {conditions}
            GROUP BY {group_by}
            ORDER BY {group_by}
        """

        return frappe.db.sql(
            query,
            filters,
            as_dict=True
        )

    else:

        query = f"""
            SELECT
                posting_date,
                account,
                voucher_type,
                voucher_no,
                party_type,
                party,
                cost_center,
                project,
                debit,
                credit
            FROM `tabGL Entry`
            WHERE docstatus < 2
            {conditions}
            ORDER BY posting_date DESC
        """

        return frappe.db.sql(
            query,
            filters,
            as_dict=True
        )