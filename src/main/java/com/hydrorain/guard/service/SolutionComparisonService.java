package com.hydrorain.guard.service;

import com.hydrorain.guard.dto.AssessmentForm;
import org.springframework.stereotype.Service;
import java.util.List;
import java.util.Map;

@Service
public class SolutionComparisonService {
    public List<Map<String, Object>> compare(AssessmentForm f) {
        boolean rechargeSiteInfo = f.getSoilType() != null && f.getWaterTableDepth() > 0 && f.getOpenArea() > 0;
        return List.of(
            Map.of("name", "Storage tank", "capacityLitres", f.getDailyDemandLitres() == null ? "Cannot estimate without daily demand and storage duration" : Math.round(f.getDailyDemandLitres()*2.0) + " L (illustrative two-day demand heuristic; confirm design)",
                "costRange", "Not estimated: no verified local unit-cost assumptions configured", "advantages", "Captures water for later use; capacity can be sized to demand", "limitations", "Requires space, maintenance and overflow planning", "suitability", "Review daily demand, available footprint and local building requirements", "status", "Site review required"),
            Map.of("name", "Recharge pit", "capacityLitres", "Requires pit dimensions and infiltration test",
                "costRange", "Not estimated: no verified local unit-cost assumptions configured", "advantages", "Can direct collected runoff toward subsurface recharge", "limitations", "Performance depends on infiltration, groundwater conditions and safe siting", "suitability", rechargeSiteInfo ? "Soil, open area and water-table depth supplied; confirm infiltration and local requirements on site" : "Insufficient soil, open-area or groundwater information for a suitability recommendation", "status", rechargeSiteInfo ? "Preliminary review only" : "Insufficient site information"),
            Map.of("name", "Recharge trench", "capacityLitres", "Requires trench dimensions and infiltration test",
                "costRange", "Not estimated: no verified local unit-cost assumptions configured", "advantages", "Linear footprint may fit some sites and distribute runoff", "limitations", "Requires suitable soil, groundwater separation and maintenance access", "suitability", rechargeSiteInfo ? "Site inputs provided; engineering and local review still required" : "Insufficient site information for a suitability recommendation", "status", rechargeSiteInfo ? "Preliminary review only" : "Insufficient site information")
        );
    }
}
