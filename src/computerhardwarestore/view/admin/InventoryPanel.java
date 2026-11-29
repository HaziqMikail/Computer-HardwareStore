package computerhardwarestore.view.admin;

import computerhardwarestore.controller.AppContext;
import computerhardwarestore.model.Product;
import computerhardwarestore.util.Formats;
import computerhardwarestore.view.common.Card;
import computerhardwarestore.view.common.Dialogs;
import computerhardwarestore.view.common.ImageLoader;
import computerhardwarestore.view.common.PageHeader;
import computerhardwarestore.view.common.Refreshable;
import computerhardwarestore.view.common.Theme;
import computerhardwarestore.view.common.Toast;
import computerhardwarestore.view.common.Ui;
import java.awt.BorderLayout;
import java.awt.Color;
import java.awt.Component;
import java.awt.Dimension;
import java.awt.GridBagConstraints;
import java.awt.GridBagLayout;
import java.awt.GridLayout;
import java.awt.Insets;
import java.awt.LayoutManager;
import java.awt.Rectangle;
import java.io.File;
import java.io.IOException;
import java.nio.file.Files;
import java.nio.file.Path;
import java.nio.file.StandardCopyOption;
import java.util.ArrayList;
import java.util.List;
import javax.swing.BorderFactory;
import javax.swing.JButton;
import javax.swing.JComboBox;
import javax.swing.JFileChooser;
import javax.swing.JLabel;
import javax.swing.JPanel;
import javax.swing.JScrollPane;
import javax.swing.JTable;
import javax.swing.JTextArea;
import javax.swing.JTextField;
import javax.swing.ListSelectionModel;
import javax.swing.ScrollPaneConstants;
import javax.swing.Scrollable;
import javax.swing.SwingConstants;
import javax.swing.event.DocumentEvent;
import javax.swing.event.DocumentListener;
import javax.swing.filechooser.FileNameExtensionFilter;
import javax.swing.table.DefaultTableCellRenderer;
import javax.swing.table.DefaultTableModel;

/**
 * Admin inventory panel: product table with a responsive side form to add, edit, delete,
 * change price/stock, and pick local files or web image links.
 * Form layout is designed to fit all screen resolutions without horizontal scrolling.
 */
public class InventoryPanel extends JPanel implements Refreshable {
    private final AppContext ctx;
    private final DefaultTableModel model = new DefaultTableModel(
            new Object[]{"ID", "Name", "Category", "Price", "Stock"}, 0) {
        @Override public boolean isCellEditable(int r, int c) { return false; }
    };
    private final JTable table = new JTable(model);
    private final JTextField search = new JTextField();
    private List<Product> products = new ArrayList<>();

    private final JTextField name = createCompactField("Product name");
    private final JComboBox<String> category = new JComboBox<>() {
        @Override
        public Dimension getPreferredSize() {
            Dimension d = super.getPreferredSize();
            d.width = 10;
            return d;
        }
    };
    private final JTextField price = createCompactField("0.00");
    private final JTextField stock = createCompactField("0");
    private final JTextArea specs = new JTextArea(3, 10);
    private final JTextField imagePath = createCompactField("Paste image URL (https://...) or choose file");
    private final JLabel preview = new JLabel("", SwingConstants.CENTER);
    private final JLabel formTitle = Ui.h2("New product");
    private final JButton saveButton = Ui.primary("Add product");
    private final JButton deleteButton = Ui.danger("Delete");
    private final JButton clearButton = Ui.secondary("Clear");
    private int editingId = 0;
    private boolean updatingPreviewProgrammatically = false;

    public InventoryPanel(AppContext ctx) {
        super(new BorderLayout(Theme.GAP, 0));
        this.ctx = ctx;
        setOpaque(false);
        setBorder(BorderFactory.createEmptyBorder(24, 28, 16, 28));

        JPanel left = Ui.transparent(new BorderLayout(0, Theme.GAP));
        JButton add = Ui.accent("+ New product");
        add.addActionListener(e -> startNew());
        JButton reload = Ui.secondary("Refresh");
        reload.addActionListener(e -> {
            refresh();
            Toast.show(this, "Inventory refreshed");
        });
        left.add(new PageHeader("Inventory", "Add products, update prices and stock.").action(reload).action(add),
                BorderLayout.NORTH);

        JPanel body = Ui.transparent(new BorderLayout(0, 10));
        search.putClientProperty("JTextField.placeholderText", "Search products by name or category...");
        search.putClientProperty("JTextField.showClearButton", true);
        search.setPreferredSize(new Dimension(10, 36));
        body.add(search, BorderLayout.NORTH);

        Ui.styleTable(table);
        table.setAutoResizeMode(JTable.AUTO_RESIZE_ALL_COLUMNS);
        table.setSelectionMode(ListSelectionModel.SINGLE_SELECTION);
        table.getColumnModel().getColumn(0).setMaxWidth(55);
        table.getColumnModel().getColumn(0).setPreferredWidth(45);
        table.getColumnModel().getColumn(1).setPreferredWidth(190);
        table.getColumnModel().getColumn(2).setPreferredWidth(110);
        table.getColumnModel().getColumn(3).setPreferredWidth(85);
        table.getColumnModel().getColumn(3).setCellRenderer(aligned(SwingConstants.RIGHT));
        table.getColumnModel().getColumn(4).setCellRenderer(new StockRenderer());
        table.getColumnModel().getColumn(4).setMaxWidth(80);
        table.getColumnModel().getColumn(4).setPreferredWidth(65);

        table.getSelectionModel().addListSelectionListener(e -> {
            if (!e.getValueIsAdjusting() && table.getSelectedRow() >= 0 && table.getSelectedRow() < products.size()) {
                edit(products.get(table.getSelectedRow()));
            }
        });

        Card tableCard = new Card(new BorderLayout()).pad(6, 6, 6, 6);
        tableCard.add(Ui.scroll(table), BorderLayout.CENTER);
        body.add(tableCard, BorderLayout.CENTER);
        left.add(body, BorderLayout.CENTER);

        add(left, BorderLayout.CENTER);
        add(buildForm(), BorderLayout.EAST);

        search.getDocument().addDocumentListener(new DocumentListener() {
            @Override public void insertUpdate(DocumentEvent e) { reloadList(); }
            @Override public void removeUpdate(DocumentEvent e) { reloadList(); }
            @Override public void changedUpdate(DocumentEvent e) { reloadList(); }
        });
        category.setEditable(true);
    }

    private JPanel buildForm() {
        Card form = new Card(new BorderLayout(0, 10)).pad(14, 16, 14, 16);
        form.setPreferredSize(new Dimension(340, 10));

        JPanel headerRow = Ui.transparent(new BorderLayout());
        headerRow.add(formTitle, BorderLayout.WEST);
        clearButton.putClientProperty("FlatLaf.style", "margin: 4,10,4,10");
        clearButton.addActionListener(e -> clearForm());
        headerRow.add(clearButton, BorderLayout.EAST);
        form.add(headerRow, BorderLayout.NORTH);

        ScrollablePanel fields = new ScrollablePanel(new GridBagLayout());
        GridBagConstraints g = new GridBagConstraints();
        g.gridx = 0;
        g.weightx = 1.0;
        g.fill = GridBagConstraints.HORIZONTAL;
        g.insets = new Insets(0, 0, 8, 0);

        int y = 0;
        y = field(fields, g, y, "Name", name);
        y = field(fields, g, y, "Category", category);

        JPanel two = Ui.transparent(new GridLayout(1, 2, 8, 0));
        two.add(labelled("Price (RM)", price));
        two.add(labelled("Stock", stock));
        g.gridy = y++;
        fields.add(two, g);

        specs.setLineWrap(true);
        specs.setWrapStyleWord(true);
        specs.setBorder(BorderFactory.createEmptyBorder(6, 8, 6, 8));
        JScrollPane specScroll = new JScrollPane(specs);
        specScroll.setPreferredSize(new Dimension(10, 60));
        specScroll.setHorizontalScrollBarPolicy(ScrollPaneConstants.HORIZONTAL_SCROLLBAR_NEVER);
        y = field(fields, g, y, "Specs (comma separated)", specScroll);

        JPanel imgRow = Ui.transparent(new BorderLayout(6, 0));
        JButton browse = Ui.secondary("Browse...");
        browse.setToolTipText("Choose local image file");
        imgRow.add(imagePath, BorderLayout.CENTER);
        imgRow.add(browse, BorderLayout.EAST);
        y = field(fields, g, y, "Image (URL or local path)", imgRow);
        browse.addActionListener(e -> chooseImage());

        imagePath.getDocument().addDocumentListener(new DocumentListener() {
            @Override public void insertUpdate(DocumentEvent e) { onImagePathTyped(); }
            @Override public void removeUpdate(DocumentEvent e) { onImagePathTyped(); }
            @Override public void changedUpdate(DocumentEvent e) { onImagePathTyped(); }
        });

        preview.setOpaque(true);
        preview.setBackground(new Color(0xFAF7F2));
        preview.setBorder(BorderFactory.createLineBorder(new Color(0xE2DBD2), 1));
        preview.setPreferredSize(new Dimension(10, 105));
        g.gridy = y++;
        fields.add(preview, g);

        JScrollPane scroll = Ui.scroll(fields);
        scroll.setHorizontalScrollBarPolicy(ScrollPaneConstants.HORIZONTAL_SCROLLBAR_NEVER);
        scroll.getVerticalScrollBar().setUnitIncrement(16);
        form.add(scroll, BorderLayout.CENTER);

        JPanel buttons = Ui.transparent(new GridLayout(1, 2, 8, 0));
        buttons.add(saveButton);
        buttons.add(deleteButton);
        form.add(buttons, BorderLayout.SOUTH);

        saveButton.addActionListener(e -> save());
        deleteButton.addActionListener(e -> delete());
        clearForm();
        return form;
    }

    private void onImagePathTyped() {
        if (updatingPreviewProgrammatically) return;
        String path = imagePath.getText().trim();
        preview.setIcon(ImageLoader.load(path, 190, 100, preview));
    }

    private static JTextField createCompactField(String placeholder) {
        JTextField tf = new JTextField() {
            @Override
            public Dimension getPreferredSize() {
                Dimension d = super.getPreferredSize();
                d.width = 10;
                return d;
            }
        };
        tf.putClientProperty("JTextField.placeholderText", placeholder);
        tf.putClientProperty("JTextField.showClearButton", true);
        tf.setPreferredSize(new Dimension(10, 36));
        tf.setMinimumSize(new Dimension(10, 36));
        return tf;
    }

    private static int field(JPanel p, GridBagConstraints g, int y, String label, Component c) {
        g.gridy = y;
        p.add(labelled(label, c), g);
        return y + 1;
    }

    private static JPanel labelled(String label, Component c) {
        JPanel p = Ui.transparent(new BorderLayout(0, 3));
        p.add(Ui.muted(label), BorderLayout.NORTH);
        p.add(c, BorderLayout.CENTER);
        return p;
    }

    private static DefaultTableCellRenderer aligned(int alignment) {
        DefaultTableCellRenderer r = new DefaultTableCellRenderer();
        r.setHorizontalAlignment(alignment);
        return r;
    }

    /** Colours the stock number: red when empty, amber when low. */
    private static class StockRenderer extends DefaultTableCellRenderer {
        StockRenderer() {
            setHorizontalAlignment(SwingConstants.CENTER);
        }

        @Override
        public Component getTableCellRendererComponent(JTable t, Object v, boolean sel, boolean focus, int r, int c) {
            super.getTableCellRendererComponent(t, v, sel, focus, r, c);
            int n = v instanceof Integer i ? i : 0;
            setFont(Theme.BOLD);
            if (!sel) setForeground(n <= 0 ? Theme.DANGER : n <= Product.LOW_STOCK ? Theme.WARNING : Theme.SUCCESS);
            return this;
        }
    }

    @Override
    public void refresh() {
        reloadList();
        try {
            List<String> cats = ctx.inventory.categories();
            Object current = category.getEditor().getItem();
            category.removeAllItems();
            for (String c : cats) category.addItem(c);
            category.setSelectedItem(current == null ? "" : current);
        } catch (Exception ex) {
            Dialogs.error(this, ex);
        }
    }

    private void reloadList() {
        try {
            products = ctx.inventory.list(search.getText());
        } catch (Exception ex) {
            Dialogs.error(this, ex);
            return;
        }
        model.setRowCount(0);
        for (Product p : products) {
            model.addRow(new Object[]{p.getId(), p.getName(), p.getCategory(),
                    Formats.money(p.getPrice()), p.getStock()});
        }
    }

    private void edit(Product p) {
        editingId = p.getId();
        formTitle.setText("Edit #" + p.getId());
        name.setText(p.getName());
        category.setSelectedItem(p.getCategory());
        price.setText(p.getPrice().toPlainString());
        stock.setText(String.valueOf(p.getStock()));
        specs.setText(p.getSpecs());
        setImage(p.getImagePath());
        updateMode();
    }

    private void updateMode() {
        saveButton.setText(editingId == 0 ? "Add product" : "Save changes");
        deleteButton.setEnabled(editingId != 0);
    }

    private void startNew() {
        clearForm();
        name.requestFocusInWindow();
        Toast.show(this, "Fill in the form on the right, then click Add product");
    }

    private void clearForm() {
        editingId = 0;
        updateMode();
        formTitle.setText("New product");
        table.clearSelection();
        name.setText("");
        category.setSelectedItem("");
        price.setText("");
        stock.setText("0");
        specs.setText("");
        setImage("");
    }

    private void setImage(String path) {
        updatingPreviewProgrammatically = true;
        try {
            imagePath.setText(path == null ? "" : path);
            preview.setIcon(ImageLoader.load(path, 190, 100, preview));
        } finally {
            updatingPreviewProgrammatically = false;
        }
    }

    private void save() {
        try {
            Object cat = category.getEditor().getItem();
            boolean isNew = editingId == 0;
            ctx.inventory.save(editingId, name.getText(), cat == null ? "" : cat.toString(), price.getText(),
                    stock.getText(), specs.getText(), imagePath.getText());
            Toast.show(this, isNew ? "Product added" : "Product updated");
            clearForm();
            refresh();
        } catch (Exception ex) {
            Dialogs.error(this, ex);
        }
    }

    private void delete() {
        if (editingId == 0) {
            Dialogs.warn(this, "Select a product in the table first.");
            return;
        }
        if (!Dialogs.confirm(this, "Delete \"" + name.getText() + "\"? Past orders keep their record of it.")) return;
        try {
            ctx.inventory.delete(editingId);
            Toast.show(this, "Product deleted");
            clearForm();
            refresh();
        } catch (Exception ex) {
            Dialogs.error(this, ex);
        }
    }

    private void chooseImage() {
        JFileChooser chooser = new JFileChooser();
        chooser.setFileFilter(new FileNameExtensionFilter("Images (png, jpg, jpeg, gif, webp)", "png", "jpg", "jpeg", "gif", "webp"));
        if (chooser.showOpenDialog(this) != JFileChooser.APPROVE_OPTION) return;
        File src = chooser.getSelectedFile();
        try {
            Path dir = Path.of("product-images");
            Files.createDirectories(dir);
            Path dest = dir.resolve(src.getName());
            if (!src.toPath().toAbsolutePath().equals(dest.toAbsolutePath())) {
                Files.copy(src.toPath(), dest, StandardCopyOption.REPLACE_EXISTING);
                ImageLoader.clearCache();
            }
            setImage(dest.toString().replace('\\', '/'));
        } catch (IOException ex) {
            Dialogs.warn(this, "Could not use that image: " + ex.getMessage());
        }
    }

    /**
     * Scrollable panel that strictly tracks the viewport width so the form NEVER triggers
     * a horizontal scrollbar.
     */
    private static class ScrollablePanel extends JPanel implements Scrollable {
        ScrollablePanel(LayoutManager layout) {
            super(layout);
            setOpaque(false);
        }

        @Override public Dimension getPreferredScrollableViewportSize() { return getPreferredSize(); }
        @Override public int getScrollableUnitIncrement(Rectangle visibleRect, int orientation, int direction) { return 16; }
        @Override public int getScrollableBlockIncrement(Rectangle visibleRect, int orientation, int direction) { return 48; }
        @Override public boolean getScrollableTracksViewportWidth() { return true; }
        @Override public boolean getScrollableTracksViewportHeight() { return false; }
    }
}
