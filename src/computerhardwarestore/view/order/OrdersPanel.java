package computerhardwarestore.view.order;

import computerhardwarestore.controller.AppContext;
import computerhardwarestore.model.Order;
import computerhardwarestore.model.OrderItem;
import computerhardwarestore.util.Formats;
import computerhardwarestore.view.common.Card;
import computerhardwarestore.view.common.Dialogs;
import computerhardwarestore.view.common.PageHeader;
import computerhardwarestore.view.common.Refreshable;
import computerhardwarestore.view.common.Theme;
import computerhardwarestore.view.common.Ui;
import java.awt.BorderLayout;
import java.awt.Component;
import java.awt.Cursor;
import java.awt.Dimension;
import java.awt.GridLayout;
import java.awt.event.MouseAdapter;
import java.awt.event.MouseEvent;
import java.math.BigDecimal;
import java.util.ArrayList;
import java.util.List;
import javax.swing.BorderFactory;
import javax.swing.JButton;
import javax.swing.JLabel;
import javax.swing.JPanel;
import javax.swing.JTable;
import javax.swing.JTextField;
import javax.swing.ListSelectionModel;
import javax.swing.SwingConstants;
import javax.swing.event.DocumentEvent;
import javax.swing.event.DocumentListener;
import javax.swing.table.DefaultTableCellRenderer;
import javax.swing.table.DefaultTableModel;

/** Order history. Customers see their own orders; in admin mode every customer's orders plus sales figures and search. */
public class OrdersPanel extends JPanel implements Refreshable {
    private static final String VIEW_RECEIPT = "View receipt";

    private final AppContext ctx;
    private final boolean adminMode;
    private final DefaultTableModel model;
    private final JTable table;
    private final JTextField search = new JTextField();
    private final JLabel empty = Ui.muted(" ");
    private final JPanel stats = Ui.transparent(new GridLayout(1, 0, 14, 0));
    private final int itemsCol;
    private final int totalCol;
    private final int receiptCol;
    private List<Order> orders = new ArrayList<>();
    private List<Order> filtered = new ArrayList<>();

    public OrdersPanel(AppContext ctx, boolean adminMode) {
        super(new BorderLayout(0, Theme.GAP));
        this.ctx = ctx;
        this.adminMode = adminMode;
        setOpaque(false);
        setBorder(BorderFactory.createEmptyBorder(24, 28, 16, 28));

        JButton reload = Ui.secondary("Refresh");
        reload.addActionListener(e -> {
            refresh();
            computerhardwarestore.view.common.Toast.show(this, "Orders refreshed");
        });
        PageHeader header = new PageHeader(adminMode ? "Orders & Sales" : "My Orders",
                adminMode ? "Review customer orders, transaction totals, and receipts." : "Everything you have bought so far.");
        header.action(reload);

        JPanel top = Ui.transparent(new BorderLayout(0, 12));
        top.add(header, BorderLayout.NORTH);
        top.add(stats, BorderLayout.CENTER);

        search.putClientProperty("JTextField.placeholderText", adminMode
                ? "Search orders by ID (#000001), customer name, product, or payment..."
                : "Search orders by ID (#000001) or product name...");
        search.putClientProperty("JTextField.showClearButton", true);
        search.setPreferredSize(new Dimension(10, 38));
        search.getDocument().addDocumentListener(new DocumentListener() {
            @Override public void insertUpdate(DocumentEvent e) { applyFilter(); }
            @Override public void removeUpdate(DocumentEvent e) { applyFilter(); }
            @Override public void changedUpdate(DocumentEvent e) { applyFilter(); }
        });
        top.add(search, BorderLayout.SOUTH);
        add(top, BorderLayout.NORTH);

        Object[] cols = adminMode
                ? new Object[]{"Order", "Customer", "Date", "Items", "Payment", "Total", ""}
                : new Object[]{"Order", "Date", "Items", "Payment", "Total", ""};
        itemsCol = adminMode ? 3 : 2;
        totalCol = cols.length - 2;
        receiptCol = cols.length - 1;
        model = new DefaultTableModel(cols, 0) {
            @Override public boolean isCellEditable(int r, int c) { return false; }
        };
        table = new JTable(model);
        Ui.styleTable(table);
        table.setAutoResizeMode(JTable.AUTO_RESIZE_ALL_COLUMNS);
        table.setSelectionMode(ListSelectionModel.SINGLE_SELECTION);
        table.setCursor(Cursor.getDefaultCursor());

        DefaultTableCellRenderer total = new DefaultTableCellRenderer();
        total.setHorizontalAlignment(SwingConstants.RIGHT);
        total.setBorder(BorderFactory.createEmptyBorder(0, 0, 0, 14));
        table.getColumnModel().getColumn(totalCol).setCellRenderer(total);
        table.getColumnModel().getColumn(receiptCol).setCellRenderer(new LinkRenderer());
        table.getColumnModel().getColumn(0).setPreferredWidth(85);
        table.getColumnModel().getColumn(0).setMaxWidth(100);
        if (adminMode) {
            table.getColumnModel().getColumn(1).setPreferredWidth(140);
            table.getColumnModel().getColumn(2).setPreferredWidth(130);
        } else {
            table.getColumnModel().getColumn(1).setPreferredWidth(140);
        }
        table.getColumnModel().getColumn(itemsCol).setPreferredWidth(260);
        table.getColumnModel().getColumn(totalCol).setPreferredWidth(100);
        table.getColumnModel().getColumn(receiptCol).setPreferredWidth(110);
        table.getColumnModel().getColumn(receiptCol).setMaxWidth(130);

        Card tableCard = new Card(new BorderLayout()).pad(6, 6, 6, 6);
        tableCard.add(Ui.scroll(table), BorderLayout.CENTER);
        empty.setHorizontalAlignment(SwingConstants.CENTER);
        tableCard.add(empty, BorderLayout.SOUTH);
        add(tableCard, BorderLayout.CENTER);

        table.addMouseListener(new MouseAdapter() {
            @Override public void mouseClicked(MouseEvent e) {
                int row = table.rowAtPoint(e.getPoint());
                int col = table.columnAtPoint(e.getPoint());
                if (row >= 0 && row < filtered.size() && col == receiptCol) {
                    ReceiptDialog.show(OrdersPanel.this, filtered.get(row));
                }
            }
        });
        table.addMouseMotionListener(new MouseAdapter() {
            @Override public void mouseMoved(MouseEvent e) {
                boolean overLink = table.rowAtPoint(e.getPoint()) >= 0
                        && table.columnAtPoint(e.getPoint()) == receiptCol;
                table.setCursor(Cursor.getPredefinedCursor(overLink ? Cursor.HAND_CURSOR : Cursor.DEFAULT_CURSOR));
            }
        });
    }

    @Override
    public void refresh() {
        try {
            orders = adminMode ? ctx.orders.allOrders() : ctx.orders.historyFor(ctx.auth.getCurrentUser());
        } catch (Exception ex) {
            Dialogs.error(this, ex);
            return;
        }
        applyFilter();
    }

    private void applyFilter() {
        String q = search.getText() == null ? "" : search.getText().trim().toLowerCase();
        filtered.clear();
        for (Order o : orders) {
            if (matches(o, q)) {
                filtered.add(o);
            }
        }
        renderTableAndStats(q);
    }

    private boolean matches(Order o, String q) {
        if (q.isEmpty()) return true;
        String idFormatted = String.format("#%06d", o.getId()).toLowerCase();
        String idRaw = String.valueOf(o.getId());
        if (idFormatted.contains(q) || idRaw.contains(q)) return true;
        if (adminMode && o.getCustomerName() != null && o.getCustomerName().toLowerCase().contains(q)) return true;
        if (o.getPaymentMethod() != null && o.getPaymentMethod().toLowerCase().contains(q)) return true;
        if (o.getOrderDate() != null && Formats.dateTime(o.getOrderDate()).toLowerCase().contains(q)) return true;
        for (OrderItem item : o.getItems()) {
            if (item.getProductName() != null && item.getProductName().toLowerCase().contains(q)) return true;
        }
        return false;
    }

    private void renderTableAndStats(String q) {
        BigDecimal revenue = BigDecimal.ZERO;
        int itemCount = 0;
        model.setRowCount(0);
        for (Order o : filtered) {
            revenue = revenue.add(o.getTotal());
            itemCount += o.getItemCount();
            String id = String.format("#%06d", o.getId());
            String list = itemList(o);
            if (adminMode) {
                model.addRow(new Object[]{id, o.getCustomerName(), Formats.dateTime(o.getOrderDate()), list,
                        o.getPaymentMethod(), Formats.money(o.getTotal()), VIEW_RECEIPT});
            } else {
                model.addRow(new Object[]{id, Formats.dateTime(o.getOrderDate()), list,
                        o.getPaymentMethod(), Formats.money(o.getTotal()), VIEW_RECEIPT});
            }
        }
        for (int row = 0; row < filtered.size(); row++) {
            table.setRowHeight(row, Math.max(46, 18 + 20 * filtered.get(row).getItems().size()));
        }

        stats.removeAll();
        stats.add(stat(adminMode ? "Revenue" : "Total spent", Formats.money(revenue)));
        stats.add(stat("Orders", String.valueOf(filtered.size())));
        stats.add(stat(adminMode ? "Items sold" : "Items bought", String.valueOf(itemCount)));
        stats.revalidate();
        stats.repaint();

        if (orders.isEmpty()) {
            empty.setText(adminMode ? "No orders yet." : "You have not placed any orders yet.");
        } else if (filtered.isEmpty()) {
            empty.setText("No orders match \"" + q + "\"");
        } else {
            empty.setText(" ");
        }
    }

    /** "2 × Razer Kraken X" on one line per product, as simple HTML for the table cell. */
    private static String itemList(Order o) {
        StringBuilder sb = new StringBuilder("<html>");
        boolean first = true;
        for (OrderItem i : o.getItems()) {
            if (!first) sb.append("<br>");
            sb.append(i.getQuantity()).append(" × ").append(Formats.html(i.getProductName()));
            first = false;
        }
        return sb.append("</html>").toString();
    }

    private static JPanel stat(String label, String value) {
        Card c = new Card(new BorderLayout(0, 2)).pad(12, 16, 12, 16);
        c.add(Ui.muted(label), BorderLayout.NORTH);
        JLabel v = new JLabel(value);
        v.setFont(Theme.H2);
        c.add(v, BorderLayout.CENTER);
        return c;
    }

    /** Draws the last column as an underlined gold link. */
    private static class LinkRenderer extends DefaultTableCellRenderer {
        LinkRenderer() {
            setHorizontalAlignment(SwingConstants.CENTER);
        }

        @Override
        public Component getTableCellRendererComponent(JTable t, Object v, boolean sel, boolean focus, int r, int c) {
            super.getTableCellRendererComponent(t, v, sel, focus, r, c);
            setText("<html><u>" + VIEW_RECEIPT + "</u></html>");
            setForeground(Theme.GOLD);
            setFont(Theme.BOLD);
            return this;
        }
    }
}
