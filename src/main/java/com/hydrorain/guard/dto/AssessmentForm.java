package com.hydrorain.guard.dto;

import jakarta.validation.constraints.NotBlank;
import jakarta.validation.constraints.Positive;
import jakarta.validation.constraints.PositiveOrZero;
import jakarta.validation.constraints.DecimalMax;
import jakarta.validation.constraints.DecimalMin;
import jakarta.validation.constraints.Size;

public class AssessmentForm {

    @NotBlank(message = "Assessment name is required")
    @Size(max = 100)
    private String assessmentName;

    @NotBlank(message = "City is required")
    @Size(max = 100)
    private String city;

    @Positive(message = "Roof area must be greater than zero")
    @DecimalMax(value = "1000000", message = "Roof area is too large")
    private double roofArea;

    @NotBlank(message = "Please select a roof type")
    private String roofType;

    @Positive(message = "Annual rainfall must be greater than zero")
    @DecimalMax(value = "10000", message = "Annual rainfall must be 10,000 mm or less")
    private double annualRainfall;

    @DecimalMin(value = "0.0", message = "Runoff coefficient must be between 0 and 1")
    @jakarta.validation.constraints.DecimalMax(value = "1.0", message = "Runoff coefficient must be between 0 and 1")
    private Double runoffCoefficient;

    @PositiveOrZero(message = "Daily demand cannot be negative")
    @DecimalMax(value = "10000000", message = "Daily demand is too large")
    private Double dailyDemandLitres;

    @NotBlank(message = "Please select a soil type")
    private String soilType;

    @PositiveOrZero(message = "Open area cannot be negative")
    private double openArea;

    @PositiveOrZero(message = "Water table depth cannot be negative")
    private double waterTableDepth;

    public String getAssessmentName() {
        return assessmentName;
    }

    public void setAssessmentName(String assessmentName) {
        this.assessmentName = assessmentName;
    }

    public String getCity() {
        return city;
    }

    public void setCity(String city) {
        this.city = city;
    }

    public double getRoofArea() {
        return roofArea;
    }

    public void setRoofArea(double roofArea) {
        this.roofArea = roofArea;
    }

    public String getRoofType() {
        return roofType;
    }

    public void setRoofType(String roofType) {
        this.roofType = roofType;
    }

    public double getAnnualRainfall() {
        return annualRainfall;
    }

    public void setAnnualRainfall(double annualRainfall) {
        this.annualRainfall = annualRainfall;
    }

    public String getSoilType() {
        return soilType;
    }

    public void setSoilType(String soilType) {
        this.soilType = soilType;
    }

    public double getOpenArea() {
        return openArea;
    }

    public void setOpenArea(double openArea) {
        this.openArea = openArea;
    }

    public double getWaterTableDepth() {
        return waterTableDepth;
    }

    public void setWaterTableDepth(double waterTableDepth) {
        this.waterTableDepth = waterTableDepth;
    }

    public Double getRunoffCoefficient() { return runoffCoefficient; }
    public void setRunoffCoefficient(Double runoffCoefficient) { this.runoffCoefficient = runoffCoefficient; }
    public Double getDailyDemandLitres() { return dailyDemandLitres; }
    public void setDailyDemandLitres(Double dailyDemandLitres) { this.dailyDemandLitres = dailyDemandLitres; }
}
