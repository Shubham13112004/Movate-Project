package com.hydrorain.guard.entity;

import jakarta.persistence.*;
import java.time.LocalDateTime;

@Entity
@Table(name = "assessments")
public class AssessmentRecord {
    @Id @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;
    private String assessmentName;
    private String city;
    private double roofArea;
    private String roofType;
    private double annualRainfall;
    private String soilType;
    private double openArea;
    private double waterTableDepth;
    private double runoffCoefficient;
    private Double dailyDemandLitres;
    private double grossAnnualLitres;
    private double netAnnualLitres;
    private LocalDateTime createdAt;

    protected AssessmentRecord() { }
    public AssessmentRecord(String name, String city, double roofArea, String roofType, double rainfall,
            String soil, double openArea, double waterDepth, double coefficient, Double demand,
            double gross, double net) {
        this.assessmentName=name; this.city=city; this.roofArea=roofArea; this.roofType=roofType;
        this.annualRainfall=rainfall; this.soilType=soil; this.openArea=openArea; this.waterTableDepth=waterDepth;
        this.runoffCoefficient=coefficient; this.dailyDemandLitres=demand; this.grossAnnualLitres=gross;
        this.netAnnualLitres=net; this.createdAt=LocalDateTime.now();
    }
    public Long getId(){return id;} public String getAssessmentName(){return assessmentName;}
    public String getCity(){return city;} public double getRoofArea(){return roofArea;}
    public String getRoofType(){return roofType;} public double getAnnualRainfall(){return annualRainfall;}
    public String getSoilType(){return soilType;} public double getOpenArea(){return openArea;}
    public double getWaterTableDepth(){return waterTableDepth;} public double getRunoffCoefficient(){return runoffCoefficient;}
    public Double getDailyDemandLitres(){return dailyDemandLitres;} public double getGrossAnnualLitres(){return grossAnnualLitres;}
    public double getNetAnnualLitres(){return netAnnualLitres;} public LocalDateTime getCreatedAt(){return createdAt;}
}
