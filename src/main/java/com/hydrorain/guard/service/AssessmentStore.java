package com.hydrorain.guard.service;

import com.hydrorain.guard.dto.AssessmentForm;
import com.hydrorain.guard.dto.CalculationResult;
import com.hydrorain.guard.entity.AssessmentRecord;
import com.hydrorain.guard.repository.AssessmentRepository;
import org.springframework.stereotype.Service;
import java.util.List;

@Service
public class AssessmentStore {
    private final AssessmentRepository repository;
    public AssessmentStore(AssessmentRepository repository) { this.repository = repository; }
    public AssessmentRecord save(AssessmentForm f, CalculationResult r) {
        return repository.save(new AssessmentRecord(f.getAssessmentName(), f.getCity(), f.getRoofArea(),
                f.getRoofType(), f.getAnnualRainfall(), f.getSoilType(), f.getOpenArea(), f.getWaterTableDepth(),
                r.getRunoffCoefficient(), f.getDailyDemandLitres(), r.getAnnualHarvestableLitres(),
                r.getNetAnnualCollectionLitres()));
    }
    public List<AssessmentRecord> all() { return repository.findAll(org.springframework.data.domain.Sort.by(org.springframework.data.domain.Sort.Direction.DESC, "createdAt")); }
    public AssessmentRecord get(long id) { return repository.findById(id).orElseThrow(() -> new IllegalArgumentException("Assessment " + id + " was not found")); }
}
