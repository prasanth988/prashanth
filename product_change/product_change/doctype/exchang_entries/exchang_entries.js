// Copyright (c) 2026, prasanth and contributors
// For license information, please see license.txt

// frappe.ui.form.on("Exchang Entries", {
// 	refresh(frm) {

// 	},
// });
// frappe.ui.form.on("Exchang Entries", {

//     sales_invoice: function(frm) {

//         if (!frm.doc.sales_invoice) {
//             return;
//         }

//         frappe.call({
//             method: "product_change.product_change.doctype.exchang_entries.exchang_entries.get_invoice_items",
//             args: {
//                 sales_invoice: frm.doc.sales_invoice
//             },
//             callback: function(r) {

//                 if (r.message) {

//                     frm.clear_table("items");

//                     r.message.forEach(function(row) {

//                         let d = frm.add_child("items");

//                         d.original_item = row.item_code;
//                         d.return_qty = row.qty;
//                         d.return_rate = row.rate;

//                     });

//                     frm.refresh_field("items");
//                 }
//             }
//         });
//     }
// }); 

//  child table lo new_item field name

frappe.ui.form.on("Exchang Entries", {

    sales_invoice: function(frm) {

        if (!frm.doc.sales_invoice) return;

        frappe.call({
            method: "product_change.product_change.doctype.exchang_entries.exchang_entries.get_invoice_items",
            args: {
                sales_invoice: frm.doc.sales_invoice
            },
            callback: function(r) {

                if (r.message) {

                    frm.clear_table("exchange_entry_item");

                    r.message.forEach(function(row) {

                        let d = frm.add_child("exchange_entry_item");

                        d.original_item = row.item_code;
                        d.return_qty = row.qty;
                        d.return_rate = row.rate;
                    });

                    frm.refresh_field("exchange_entry_item");
                }
            }
        });
    }
    
});