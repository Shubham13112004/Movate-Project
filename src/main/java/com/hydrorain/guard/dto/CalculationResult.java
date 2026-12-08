package com.hydrorain.guard.dto;

public class CalculationResult {

    private double runoffCoefficient;
    private double annualHarvestableLitres;
    private double firstFlushLitres;
    private double dailyAverageLitres;
    private double netAnnualCollectionLitres;
    private Double annualDemandLitres;
    private Double estimatedSavingsLitres;
    private String formula;

    public double getRunoffCoefficient() {
        return runoffCoefficient;
    }

    public void setRunoffCoefficient(double runoffCoefficient) {
        this.runoffCoefficient = runoffCoefficient;
    }

    public double getAnnualHarvestableLitres() {
        return annualHarvestableLitres;
    }

    public void setAnnualHarvestableLitres(double annualHarvestableLitres) {
        this.annualHarvestableLitres = annualHarvestableLitres;
    }

    public double getFirstFlushLitres() {
        return firstFlushLitres;
    }

    public void setFirstFlushLitres(double firstFlushLitres) {
        this.firstFlushLitres = firstFlushLitres;
    }

    public double getDailyAverageLitres() {
        return dailyAverageLitres;
    }

    public void setDailyAverageLitres(double dailyAverageLitres) {
        this.dailyAverageLitres = dailyAverageLitres;
    }
    public double getNetAnnualCollectionLitres() { return netAnnualCollectionLitres; }
    public void setNetAnnualCollectionLitres(double value) { this.netAnnualCollectionLitres = value; }
    public Double getAnnualDemandLitres() { return annualDemandLitres; }
    public void setAnnualDemandLitres(Double value) { this.annualDemandLitres = value; }
    public Double getEstimatedSavingsLitres() { return estimatedSavingsLitres; }
    public void setEstimatedSavingsLitres(Double value) { this.estimatedSavingsLitres = value; }
    public String getFormula() { return formula; }
    public void setFormula(String formula) { this.formula = formula; }
}
