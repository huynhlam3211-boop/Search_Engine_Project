package com.vnsearch.storage;

import java.io.IOException;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.Properties;

/** Startup-only source fingerprint. A nonempty index can still belong to the wrong corpus. */
public final class IndexSource {
    private IndexSource() { }

    public static String fingerprint(String corpus) throws IOException {
        Path path = Path.of(corpus).toAbsolutePath().normalize();
        return path + "|" + Files.size(path) + "|" + Files.getLastModifiedTime(path).toMillis();
    }

    public static boolean matches(String index, String corpus) throws IOException {
        Path manifest = Path.of(index + ".source");
        if (!Files.isRegularFile(manifest)) return false;
        Properties properties = new Properties();
        try (var input = Files.newInputStream(manifest)) { properties.load(input); }
        return fingerprint(corpus).equals(properties.getProperty("corpus"));
    }

    public static void save(String index, String fingerprint) throws IOException {
        Properties properties = new Properties();
        properties.setProperty("corpus", fingerprint);
        try (var output = Files.newOutputStream(Path.of(index + ".source"))) {
            properties.store(output, "Index source path, bytes and modification time; checked at startup only");
        }
    }
}
