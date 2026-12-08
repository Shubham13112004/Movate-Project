package com.hydrorain.guard.service;

import com.hydrorain.guard.dto.AssessmentForm;
import com.hydrorain.guard.dto.CalculationResult;
import org.springframework.stereotype.Service;

@Service
public class RainwaterCalculationService {

    public CalculationResult calculate(AssessmentForm form) {

        double coefficient = form.getRunoffCoefficient() == null
                ? getRunoffCoefficient(form.getRoofType()) : form.getRunoffCoefficient();

        double annualVolume =
                form.getRoofArea() * form.getAnnualRainfall() * coefficient;

        // Assume first 1 mm of rain is discarded
        double firstFlushVolume = form.getRoofArea() * 1.0;

        double netAnnualVolume = Math.max(0, annualVolume - firstFlushVolume);
        double dailyAverage = netAnnualVolume / 365.0;

        CalculationResult result = new CalculationResult();

        result.setRunoffCoefficient(coefficient);
        result.setAnnualHarvestableLitres(annualVolume);
        result.setFirstFlushLitres(firstFlushVolume);
        result.setDailyAverageLitres(dailyAverage);
        result.setNetAnnualCollectionLitres(netAnnualVolume);
        result.setFormula("Gross potential (L) = roof area (m²) × annual rainfall (mm) × runoff coefficient. " +
                "Net estimate subtracts one assumed 1 mm first-flush event. Actual yield depends on rainfall " +
                "distribution, conveyance and storage losses.");
        if (form.getDailyDemandLitres() != null && form.getDailyDemandLitres() > 0) {
            double demand = form.getDailyDemandLitres() * 365.0;
            result.setAnnualDemandLitres(demand);
            result.setEstimatedSavingsLitres(Math.min(netAnnualVolume, demand));
        }

        return result;
    }

    private double getRunoffCoefficient(String roofType) {

        return switch (roofType.toLowerCase()) {
            case "rcc" -> 0.85;
            case "metal" -> 0.90;
            case "tile" -> 0.75;
            case "asphalt" -> 0.80;
            case "green" -> 0.50;
            default -> 0.80;
        };
    }
}
