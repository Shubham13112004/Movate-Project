package com.hydrorain.guard.service;

import com.hydrorain.guard.dto.AssessmentForm;
import com.hydrorain.guard.entity.AssessmentRecord;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.stereotype.Service;
import org.springframework.web.client.RestClient;
import org.springframework.http.MediaType;
import org.springframework.http.client.JdkClientHttpRequestFactory;
import com.fasterxml.jackson.databind.ObjectMapper;
import java.util.LinkedHashMap;
import java.util.Map;

@Service
public class ReportDataService {
    private final AssessmentStore store;
    private final RainwaterCalculationService calculator;
    private final SolutionComparisonService comparison;
    private final RestClient ai;
    private final ObjectMapper objectMapper;
    public ReportDataService(AssessmentStore store, RainwaterCalculationService calculator,
            SolutionComparisonService comparison, @Value("${ai.service.base-url}") String aiUrl, ObjectMapper objectMapper) {
        this.store=store; this.calculator=calculator; this.comparison=comparison;
        var httpClient=java.net.http.HttpClient.newBuilder().version(java.net.http.HttpClient.Version.HTTP_1_1).build();
        this.ai=RestClient.builder().requestFactory(new JdkClientHttpRequestFactory(httpClient)).baseUrl(aiUrl).build(); this.objectMapper=objectMapper;
    }
    public Map<String,Object> build(long id) {
        AssessmentRecord a=store.get(id);
        AssessmentForm f=new AssessmentForm(); f.setAssessmentName(a.getAssessmentName()); f.setCity(a.getCity());
        f.setRoofArea(a.getRoofArea()); f.setRoofType(a.getRoofType()); f.setAnnualRainfall(a.getAnnualRainfall());
        f.setSoilType(a.getSoilType()); f.setOpenArea(a.getOpenArea()); f.setWaterTableDepth(a.getWaterTableDepth());
        f.setRunoffCoefficient(a.getRunoffCoefficient()); f.setDailyDemandLitres(a.getDailyDemandLitres());
        Map<String,Object> data=new LinkedHashMap<>(); data.put("assessment",a); data.put("calculation",calculator.calculate(f));
        data.put("solutions",comparison.compare(f));
        data.put("rainfallAnalysis",optionalGet("/api/rainfall/latest"));
        Map<?,?> status=optionalGet("/health");
        if (Boolean.TRUE.equals(status.get("configured"))) {
            try { data.put("aiExplanation", ai.post().uri("/api/chat").contentType(MediaType.APPLICATION_JSON).body(objectMapper.writeValueAsBytes(Map.of("question","Explain this saved assessment. State the calculation estimate and assumptions and note important limitations.","assessment_id",id))).retrieve().body(Map.class)); }
            catch (Exception ignored) { data.put("aiExplanation",null); }
        } else data.put("aiExplanation",null);
        data.put("knowledgeSources", "No document search was run while generating this report.");
        return data;
    }
    private Map<?,?> optionalGet(String path) {
        try { Map<?,?> result=ai.get().uri(path).retrieve().body(Map.class); return result == null ? Map.of("available",false) : result; }
        catch (Exception ignored) { return Map.of("available",false,"message","AI service is not available."); }
    }
}
