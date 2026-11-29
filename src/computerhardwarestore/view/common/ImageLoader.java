package computerhardwarestore.view.common;

import java.awt.Color;
import java.awt.Font;
import java.awt.FontMetrics;
import java.awt.Graphics2D;
import java.awt.RenderingHints;
import java.awt.image.BufferedImage;
import java.io.File;
import java.io.FileOutputStream;
import java.io.IOException;
import java.io.InputStream;
import java.net.HttpURLConnection;
import java.net.URL;
import java.nio.charset.StandardCharsets;
import java.security.MessageDigest;
import java.util.HashMap;
import java.util.HashSet;
import java.util.Map;
import java.util.Set;
import java.util.concurrent.ExecutorService;
import java.util.concurrent.Executors;
import javax.imageio.ImageIO;
import javax.swing.ImageIcon;
import javax.swing.JLabel;
import javax.swing.SwingUtilities;

/**
 * Loads product images from web URLs (HTTP/HTTPS), classpath resources, or local file paths.
 * Web images are cached to disk in "product-images/cache/" and loaded asynchronously so the
 * UI never freezes.
 */
public final class ImageLoader {
    private static final Map<String, ImageIcon> CACHE = new HashMap<>();
    private static final Set<String> DOWNLOADING = new HashSet<>();
    private static final File DISK_CACHE_DIR = new File("product-images/cache");
    private static final ExecutorService DOWNLOAD_POOL = Executors.newFixedThreadPool(4, r -> {
        Thread t = new Thread(r, "image-downloader");
        t.setDaemon(true);
        return t;
    });

    static {
        if (!DISK_CACHE_DIR.exists()) {
            DISK_CACHE_DIR.mkdirs();
        }
    }

    private ImageLoader() {}

    /** Forgets cached pictures, e.g. after an admin replaces an image file with the same name. */
    public static synchronized void clearCache() {
        CACHE.clear();
    }

    public static ImageIcon load(String path, int width, int height) {
        return load(path, width, height, null);
    }

    /**
     * Loads an image scaled to width x height. If the image is a remote URL not yet cached,
     * returns a placeholder immediately and asynchronously populates the target JLabel when ready.
     */
    public static ImageIcon load(String path, int width, int height, JLabel target) {
        if (path == null || path.isBlank()) {
            return placeholder("No image", width, height);
        }

        String key = path + "@" + width + "x" + height;
        synchronized (CACHE) {
            ImageIcon cached = CACHE.get(key);
            if (cached != null) return cached;
        }

        if (isHttpUrl(path)) {
            File cachedFile = getDiskCacheFile(path);
            if (cachedFile.isFile() && cachedFile.length() > 0) {
                ImageIcon icon = createFromSource(readLocalFile(cachedFile), width, height);
                synchronized (CACHE) {
                    CACHE.put(key, icon);
                }
                return icon;
            }

            // Remote URL needs to be fetched
            scheduleAsyncDownload(path, width, height, target);
            return placeholder("Loading...", width, height);
        }

        // Local resource or file
        ImageIcon icon = create(path, width, height);
        synchronized (CACHE) {
            CACHE.put(key, icon);
        }
        return icon;
    }

    private static boolean isHttpUrl(String path) {
        return path.startsWith("http://") || path.startsWith("https://");
    }

    private static void scheduleAsyncDownload(String urlString, int width, int height, JLabel target) {
        synchronized (DOWNLOADING) {
            if (DOWNLOADING.contains(urlString)) {
                return;
            }
            DOWNLOADING.add(urlString);
        }

        DOWNLOAD_POOL.submit(() -> {
            try {
                File cachedFile = downloadToCache(urlString);
                if (cachedFile != null && cachedFile.isFile()) {
                    BufferedImage img = readLocalFile(cachedFile);
                    if (img != null) {
                        String key = urlString + "@" + width + "x" + height;
                        ImageIcon icon = createFromSource(img, width, height);
                        synchronized (CACHE) {
                            CACHE.put(key, icon);
                        }
                        if (target != null) {
                            SwingUtilities.invokeLater(() -> {
                                target.setIcon(icon);
                                target.repaint();
                            });
                        }
                    }
                }
            } catch (Exception ignored) {
            } finally {
                synchronized (DOWNLOADING) {
                    DOWNLOADING.remove(urlString);
                }
            }
        });
    }

    private static File downloadToCache(String urlString) {
        File targetFile = getDiskCacheFile(urlString);
        if (targetFile.isFile() && targetFile.length() > 0) {
            return targetFile;
        }

        File tempFile = new File(DISK_CACHE_DIR, targetFile.getName() + ".tmp");
        HttpURLConnection conn = null;
        try {
            URL url = new URL(urlString);
            conn = (HttpURLConnection) url.openConnection();
            conn.setRequestProperty("User-Agent", "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36");
            conn.setConnectTimeout(6000);
            conn.setReadTimeout(8000);
            conn.setInstanceFollowRedirects(true);
            conn.connect();

            int code = conn.getResponseCode();
            if (code >= 200 && code < 300) {
                try (InputStream in = conn.getInputStream();
                     FileOutputStream out = new FileOutputStream(tempFile)) {
                    byte[] buffer = new byte[8192];
                    int len;
                    while ((len = in.read(buffer)) != -1) {
                        out.write(buffer, 0, len);
                    }
                }
                if (tempFile.length() > 0) {
                    if (targetFile.exists()) targetFile.delete();
                    tempFile.renameTo(targetFile);
                    return targetFile;
                }
            }
        } catch (IOException e) {
            // Download failed; will show placeholder
        } finally {
            if (conn != null) conn.disconnect();
            if (tempFile.exists()) tempFile.delete();
        }
        return null;
    }

    private static File getDiskCacheFile(String urlString) {
        return new File(DISK_CACHE_DIR, hash(urlString) + ".img");
    }

    private static String hash(String input) {
        try {
            MessageDigest md = MessageDigest.getInstance("MD5");
            byte[] bytes = md.digest(input.getBytes(StandardCharsets.UTF_8));
            StringBuilder sb = new StringBuilder();
            for (byte b : bytes) {
                sb.append(String.format("%02x", b));
            }
            return sb.toString();
        } catch (Exception e) {
            return String.valueOf(input.hashCode());
        }
    }

    private static ImageIcon create(String path, int width, int height) {
        BufferedImage source = read(path);
        return createFromSource(source, width, height);
    }

    private static ImageIcon createFromSource(BufferedImage source, int width, int height) {
        if (source == null) {
            return placeholder("No image", width, height);
        }
        BufferedImage out = new BufferedImage(width, height, BufferedImage.TYPE_INT_ARGB);
        Graphics2D g = out.createGraphics();
        try {
            g.setRenderingHint(RenderingHints.KEY_INTERPOLATION, RenderingHints.VALUE_INTERPOLATION_BICUBIC);
            g.setRenderingHint(RenderingHints.KEY_ANTIALIASING, RenderingHints.VALUE_ANTIALIAS_ON);
            double scale = Math.min((double) width / source.getWidth(), (double) height / source.getHeight());
            int w = Math.max(1, (int) Math.round(source.getWidth() * scale));
            int h = Math.max(1, (int) Math.round(source.getHeight() * scale));
            g.drawImage(source, (width - w) / 2, (height - h) / 2, w, h, null);
        } finally {
            g.dispose();
        }
        return new ImageIcon(out);
    }

    private static ImageIcon placeholder(String text, int width, int height) {
        BufferedImage out = new BufferedImage(width, height, BufferedImage.TYPE_INT_ARGB);
        Graphics2D g = out.createGraphics();
        try {
            g.setRenderingHint(RenderingHints.KEY_ANTIALIASING, RenderingHints.VALUE_ANTIALIAS_ON);
            g.setColor(new Color(240, 238, 234));
            g.fillRect(0, 0, width, height);
            g.setColor(new Color(150, 150, 150));
            g.setFont(new Font("Arial", Font.PLAIN, 13));
            FontMetrics fm = g.getFontMetrics();
            g.drawString(text, (width - fm.stringWidth(text)) / 2, height / 2 + fm.getAscent() / 2 - 2);
        } finally {
            g.dispose();
        }
        return new ImageIcon(out);
    }

    private static BufferedImage readLocalFile(File file) {
        try {
            return ImageIO.read(file);
        } catch (IOException | RuntimeException e) {
            return null;
        }
    }

    private static BufferedImage read(String path) {
        if (path == null || path.isBlank()) return null;
        try {
            URL url = ImageLoader.class.getClassLoader().getResource(path);
            if (url != null) return ImageIO.read(url);
            File file = new File(path);
            return file.isFile() ? ImageIO.read(file) : null;
        } catch (IOException | RuntimeException e) {
            return null;
        }
    }
}
