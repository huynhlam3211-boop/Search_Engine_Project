package com.vnsearch.ranking;

import org.springframework.beans.factory.annotation.Value;
import org.springframework.stereotype.Component;

/** Validated field relevance settings. Relevance tiers are structural, independent of weights. */
@Component
public class RankingSettings {
    @Value("${app.ranking.fields.title:0.60}") private double title = .60;
    @Value("${app.ranking.fields.description:0.20}") private double description = .20;
    @Value("${app.ranking.fields.body:0.15}") private double body = .15;
    @Value("${app.ranking.fields.url:0.05}") private double url = .05;
    @Value("${app.ranking.accent-insensitive:true}") private boolean accentInsensitive = true;
    @Value("${app.ranking.accent-discount:0.50}") private double accentDiscount = .5;
    @Value("${app.ranking.debug:false}") private boolean debug;

    public RankingSettings() { }

    public RankingSettings(double title, double description, double body, double url,
                           boolean accentInsensitive, double accentDiscount, boolean debug) {
        this.title = title; this.description = description; this.body = body; this.url = url;
        this.accentInsensitive = accentInsensitive; this.accentDiscount = accentDiscount;
        this.debug = debug;
        validate();
    }

    public void validate() {
        for (double value : new double[]{title, description, body, url}) {
            if (!Double.isFinite(value) || value < 0) throw new IllegalArgumentException("Ranking weights/bonuses must be finite and nonnegative");
        }
        if (!Double.isFinite(title + description + body + url) || title + description + body + url <= 0)
            throw new IllegalArgumentException("At least one field weight must be positive");
        if (!Double.isFinite(accentDiscount) || accentDiscount < 0 || accentDiscount >= 1)
            throw new IllegalArgumentException("Accent discount must be in [0,1)");
    }

    public double[] weights() {
        validate();
        double sum = title + description + body + url;
        return new double[]{title / sum, description / sum, body / sum, url / sum};
    }
    public boolean accentInsensitive() { return accentInsensitive; }
    public double accentDiscount() { return accentDiscount; }
    public boolean debug() { return debug; }
}
